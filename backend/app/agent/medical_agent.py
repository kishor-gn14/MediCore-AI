import asyncio
import logging
import time
from typing import List, Annotated, TypedDict

from langchain_core.messages import (
    BaseMessage, HumanMessage, AIMessage, SystemMessage, ToolMessage
)
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode

from app.config import config
from app.agent.prompts import SYSTEM_PROMPT
from app.agent.agent_tools import MEDICAL_TOOLS, set_session
from app.safety.hallucination_detector import hallucination_detector
from app.database import get_conversation_history, save_conversation

logger = logging.getLogger(__name__)

# ── Model priority list ───────────────────────────────────────────────────────
# tool-use-preview models are fine-tuned for function calling — most reliable
FALLBACK_MODELS = [
    "meta-llama/llama-4-scout-17b-16e-instruct",
    "llama-3.3-70b-versatile",
    "llama-3.3-70b-versatile",
    "llama-3.1-8b-instant",
]

def _should_retry(error: Exception) -> bool:
    """Return True for errors that warrant trying the next model."""
    msg = str(error).lower()
    return any(k in msg for k in [
        "rate_limit", "429", "413",
        "tool_use_failed", "failed to call a function",
        "failed_generation", "model_decommissioned"
    ])

# ── State ─────────────────────────────────────────────────────────────────────

class AgentState(TypedDict):
    messages:          Annotated[List[BaseMessage], lambda x, y: x + y]
    session_id:        str
    retrieved_context: str
    confidence_score:  float
    is_flagged:        bool
    tool_calls_count:  int

# ── Nodes ─────────────────────────────────────────────────────────────────────

def agent_node(state: AgentState) -> AgentState:
    """LLM reasoning node with automatic model fallback."""
    last_error = None

    for model_name in FALLBACK_MODELS:
        try:
            logger.info("Trying model: %s", model_name)
            _llm = ChatGroq(
                api_key=config.GROQ_API_KEY,
                model=model_name,
                temperature=0,       # 0 = most deterministic tool calls
                max_tokens=1024
            )
            response = _llm.bind_tools(MEDICAL_TOOLS).invoke(state["messages"])
            logger.info("Success with model: %s", model_name)
            return {**state, "messages": [response]}

        except Exception as e:
            if _should_retry(e):
                logger.warning("Model %s failed: %s — trying next model",
                               model_name, str(e)[:120])
                last_error = e
                continue
            # Non-retryable error — raise immediately
            raise

    # All models failed
    logger.error("All models failed. Last error: %s", last_error)
    raise last_error


def tool_node(state: AgentState) -> AgentState:
    """Execute tool and collect output — trimmed to prevent token overflow."""
    executor = ToolNode(MEDICAL_TOOLS)
    result   = executor.invoke(state)
    outputs  = [m.content for m in result["messages"] if isinstance(m, ToolMessage)]

    # Trim each tool output to 800 chars to prevent token explosion
    trimmed = [o[:800] for o in outputs]

    return {
        **result,
        "retrieved_context": state["retrieved_context"] + "\n" + "\n\n".join(trimmed),
        "tool_calls_count":  state["tool_calls_count"] + 1,
    }


def hallucination_node(state: AgentState) -> AgentState:
    """NLI entailment check on the final AI response."""
    final_text = ""
    for msg in reversed(state["messages"]):
        if isinstance(msg, AIMessage) and not getattr(msg, "tool_calls", None):
            final_text = msg.content
            break

    if final_text and state["retrieved_context"]:
        confidence, flagged = hallucination_detector.check(
            final_text, state["retrieved_context"])
    else:
        confidence, flagged = 0.85, False

    return {**state, "confidence_score": confidence, "is_flagged": flagged}


def router(state: AgentState) -> str:
    """Route after agent node."""
    last = state["messages"][-1]
    if state["tool_calls_count"] >= 5:
        return "hallucination_check"
    if isinstance(last, AIMessage) and getattr(last, "tool_calls", None):
        return "tools"
    return "hallucination_check"

# ── Graph ─────────────────────────────────────────────────────────────────────

def build_agent():
    g = StateGraph(AgentState)
    g.add_node("agent",               agent_node)
    g.add_node("tools",               tool_node)
    g.add_node("hallucination_check", hallucination_node)
    g.set_entry_point("agent")
    g.add_conditional_edges("agent", router, {
        "tools":               "tools",
        "hallucination_check": "hallucination_check"
    })
    g.add_edge("tools",               "agent")
    g.add_edge("hallucination_check", END)
    return g.compile()

medical_agent = build_agent()

# ── Public interface ──────────────────────────────────────────────────────────

async def chat(user_message: str, session_id: str) -> dict:
    t0 = time.time()
    set_session(session_id)

    # Limit to 2 turns to keep token count low
    history  = await get_conversation_history(session_id, limit=2)
    messages: List[BaseMessage] = [SystemMessage(content=SYSTEM_PROMPT)]
    for h in history:
        messages.append(HumanMessage(content=h["user_message"]))
        # Trim previous bot responses to 300 chars
        messages.append(AIMessage(content=h["bot_response"][:300]))
    messages.append(HumanMessage(content=user_message))

    initial_state = AgentState(
        messages=messages,
        session_id=session_id,
        retrieved_context="",
        confidence_score=0.85,
        is_flagged=False,
        tool_calls_count=0
    )

    final_state = await asyncio.get_event_loop().run_in_executor(
        None, medical_agent.invoke, initial_state)

    bot_response = ""
    for msg in reversed(final_state["messages"]):
        if isinstance(msg, AIMessage) and not getattr(msg, "tool_calls", None):
            bot_response = msg.content
            break

    if final_state["is_flagged"]:
        bot_response += "\n\n⚠️ *Please verify with a qualified healthcare professional.*"

    latency_ms = int((time.time() - t0) * 1000)

    await save_conversation(
        session_id, user_message, bot_response,
        final_state["retrieved_context"][:1000],
        final_state["confidence_score"],
        final_state["is_flagged"]
    )

    return {
        "response":         bot_response,
        "session_id":       session_id,
        "confidence_score": final_state["confidence_score"],
        "is_flagged":       final_state["is_flagged"],
        "latency_ms":       latency_ms,
        "tool_calls":       final_state["tool_calls_count"]
    }