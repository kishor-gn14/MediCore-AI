import uuid, logging, time
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, BackgroundTasks, Query
from fastapi.middleware.cors import CORSMiddleware
from app.config import config
from app.database import (get_pool, close_pool, get_all_patients, get_all_doctors,
                          get_all_appointments, get_patient_by_id, get_doctor_by_id,
                          get_appointments_by_patient, get_records_by_patient,
                          get_conversation_history)
from app.retrieval.retrieval_engine import retrieval_engine
from app.agent.medical_agent import chat
from app.models.schemas import (ChatRequest, ChatResponse, RetrievalRequest, HealthResponse)

logging.basicConfig(level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s")
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting MediCore AI API...")
    await get_pool()
    if not retrieval_engine.load_index():
        await retrieval_engine.build_index()
    yield
    await close_pool()

app = FastAPI(title="MediCore AI — Medical Assistant API",
              description="Agentic AI medical assistant with RAG + LangGraph",
              version="1.0.0", lifespan=lifespan)

app.add_middleware(CORSMiddleware, allow_origins=["*"],
                   allow_methods=["*"], allow_headers=["*"])

# ── Chat ──────────────────────────────────────────────────────────────────────

@app.post("/chat", response_model=ChatResponse, tags=["Chat"])
async def chat_endpoint(req: ChatRequest):
    session_id = req.session_id or str(uuid.uuid4())
    try:
        result = await chat(req.message, session_id)
        return ChatResponse(**result)
    except Exception as e:
        logger.error("Chat error: %s", e, exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))

# ── Patients ──────────────────────────────────────────────────────────────────

@app.get("/patients", tags=["Patients"])
async def list_patients():
    return await get_all_patients()

@app.get("/patients/{patient_id}", tags=["Patients"])
async def get_patient(patient_id: str):
    p = await get_patient_by_id(patient_id)
    if not p: raise HTTPException(404, "Patient not found")
    return p

@app.get("/patients/{patient_id}/appointments", tags=["Patients"])
async def patient_appointments(patient_id: str):
    return await get_appointments_by_patient(patient_id)

@app.get("/patients/{patient_id}/records", tags=["Patients"])
async def patient_records(patient_id: str):
    return await get_records_by_patient(patient_id)

# ── Doctors ───────────────────────────────────────────────────────────────────

@app.get("/doctors", tags=["Doctors"])
async def list_doctors():
    return await get_all_doctors()

@app.get("/doctors/{doctor_id}", tags=["Doctors"])
async def get_doctor(doctor_id: str):
    d = await get_doctor_by_id(doctor_id)
    if not d: raise HTTPException(404, "Doctor not found")
    return d

# ── Appointments ──────────────────────────────────────────────────────────────

@app.get("/appointments", tags=["Appointments"])
async def list_appointments():
    return await get_all_appointments()

# ── Retrieval ─────────────────────────────────────────────────────────────────

@app.post("/retrieve", tags=["Retrieval"])
async def retrieve_endpoint(req: RetrievalRequest):
    t0      = time.time()
    results = retrieval_engine.retrieve(req.query, req.category, req.top_k or 3)
    return {"query": req.query, "results": results,
            "count": len(results), "latency_ms": int((time.time()-t0)*1000)}

@app.post("/admin/rebuild-index", tags=["Admin"])
async def rebuild_index(background_tasks: BackgroundTasks):
    background_tasks.add_task(retrieval_engine.build_index)
    return {"message": "Index rebuild started"}

# ── Sessions ──────────────────────────────────────────────────────────────────

@app.get("/sessions/{session_id}/history", tags=["Sessions"])
async def session_history(session_id: str, limit: int = Query(10, le=50)):
    h = await get_conversation_history(session_id, limit)
    return {"session_id": session_id, "history": h, "count": len(h)}

# ── Health ────────────────────────────────────────────────────────────────────

@app.get("/health", response_model=HealthResponse, tags=["Health"])
async def health():
    return HealthResponse(status="healthy", service="medicore-ai",
                          index_ready=retrieval_engine.is_built,
                          index_chunks=len(retrieval_engine.corpus))

@app.get("/", tags=["Health"])
async def root():
    return {"service": "MediCore AI", "docs": "/docs"}