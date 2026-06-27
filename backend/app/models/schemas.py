from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=2000)
    session_id: Optional[str] = None

class ChatResponse(BaseModel):
    response: str
    session_id: str
    confidence_score: float
    is_flagged: bool
    latency_ms: int
    tool_calls: int

class RetrievalRequest(BaseModel):
    query: str
    category: Optional[str] = None
    top_k: Optional[int] = Field(default=3, ge=1, le=10)

class HealthResponse(BaseModel):
    status: str
    service: str
    index_ready: bool
    index_chunks: int