import json
import logging
from typing import Optional, List, Dict
import asyncpg
from app.config import config

logger = logging.getLogger(__name__)
_pool: Optional[asyncpg.Pool] = None

async def get_pool() -> asyncpg.Pool:
    global _pool
    if _pool is None:
        _pool = await asyncpg.create_pool(config.DATABASE_URL, min_size=5, max_size=20)
        logger.info("Database pool created")
    return _pool

async def close_pool():
    global _pool
    if _pool:
        await _pool.close()
        _pool = None

# ── Patients ──────────────────────────────────────────────────────────────────

async def get_patient_by_id(patient_id: str) -> Optional[Dict]:
    pool = await get_pool()
    async with pool.acquire() as conn:
        row = await conn.fetchrow(
            "SELECT * FROM patients WHERE patient_id = $1", patient_id.upper())
        return dict(row) if row else None

async def get_patients_by_name(name: str) -> List[Dict]:
    pool = await get_pool()
    async with pool.acquire() as conn:
        rows = await conn.fetch(
            "SELECT * FROM patients WHERE LOWER(full_name) LIKE LOWER($1)", f"%{name}%")
        return [dict(r) for r in rows]

async def get_all_patients() -> List[Dict]:
    pool = await get_pool()
    async with pool.acquire() as conn:
        rows = await conn.fetch("SELECT * FROM patients ORDER BY full_name")
        return [dict(r) for r in rows]

# ── Doctors ───────────────────────────────────────────────────────────────────

async def get_doctor_by_id(doctor_id: str) -> Optional[Dict]:
    pool = await get_pool()
    async with pool.acquire() as conn:
        row = await conn.fetchrow(
            "SELECT * FROM doctors WHERE doctor_id = $1", doctor_id.upper())
        return dict(row) if row else None

async def get_doctors_by_department(dept: str) -> List[Dict]:
    pool = await get_pool()
    async with pool.acquire() as conn:
        rows = await conn.fetch(
            "SELECT * FROM doctors WHERE LOWER(department) LIKE LOWER($1) AND status='active'",
            f"%{dept}%")
        return [dict(r) for r in rows]

async def get_all_doctors() -> List[Dict]:
    pool = await get_pool()
    async with pool.acquire() as conn:
        rows = await conn.fetch("SELECT * FROM doctors WHERE status='active' ORDER BY department, full_name")
        return [dict(r) for r in rows]

# ── Appointments ──────────────────────────────────────────────────────────────

async def get_appointments_by_patient(patient_id: str) -> List[Dict]:
    pool = await get_pool()
    async with pool.acquire() as conn:
        rows = await conn.fetch(
            """SELECT a.*, d.full_name as doctor_name, d.specialization
               FROM appointments a
               JOIN doctors d ON a.doctor_id = d.doctor_id
               WHERE a.patient_id = $1 ORDER BY a.appointment_date DESC""",
            patient_id.upper())
        return [dict(r) for r in rows]

async def get_appointments_by_doctor(doctor_id: str) -> List[Dict]:
    pool = await get_pool()
    async with pool.acquire() as conn:
        rows = await conn.fetch(
            """SELECT a.*, p.full_name as patient_name
               FROM appointments a
               JOIN patients p ON a.patient_id = p.patient_id
               WHERE a.doctor_id = $1 ORDER BY a.appointment_date DESC""",
            doctor_id.upper())
        return [dict(r) for r in rows]

async def get_all_appointments() -> List[Dict]:
    pool = await get_pool()
    async with pool.acquire() as conn:
        rows = await conn.fetch(
            """SELECT a.*, p.full_name as patient_name, d.full_name as doctor_name
               FROM appointments a
               JOIN patients p ON a.patient_id = p.patient_id
               JOIN doctors d ON a.doctor_id = d.doctor_id
               ORDER BY a.appointment_date DESC""")
        return [dict(r) for r in rows]

# ── Medical Records ───────────────────────────────────────────────────────────

async def get_records_by_patient(patient_id: str) -> List[Dict]:
    pool = await get_pool()
    async with pool.acquire() as conn:
        rows = await conn.fetch(
            """SELECT r.*, d.full_name as doctor_name, d.specialization
               FROM medical_records r
               JOIN doctors d ON r.doctor_id = d.doctor_id
               WHERE r.patient_id = $1 ORDER BY r.visit_date DESC""",
            patient_id.upper())
        return [dict(r) for r in rows]

# ── Knowledge Docs ────────────────────────────────────────────────────────────

async def get_all_knowledge_docs() -> List[Dict]:
    pool = await get_pool()
    async with pool.acquire() as conn:
        rows = await conn.fetch("SELECT * FROM medical_knowledge")
        return [dict(r) for r in rows]

# ── Conversation ──────────────────────────────────────────────────────────────

async def save_conversation(session_id, user_msg, bot_response, context, confidence, flagged):
    pool = await get_pool()
    async with pool.acquire() as conn:
        await conn.execute("""
            INSERT INTO conversation_history
            (session_id,user_message,bot_response,retrieved_context,confidence_score,flagged)
            VALUES ($1,$2,$3,$4,$5,$6)
        """, session_id, user_msg, bot_response, context, confidence, flagged)

async def get_conversation_history(session_id: str, limit: int = 6) -> List[Dict]:
    pool = await get_pool()
    async with pool.acquire() as conn:
        rows = await conn.fetch("""
            SELECT user_message, bot_response, created_at
            FROM conversation_history WHERE session_id=$1
            ORDER BY created_at DESC LIMIT $2
        """, session_id, limit)
        return [dict(r) for r in reversed(rows)]

async def log_agent_action(session_id, tool, tool_input, tool_output, latency_ms):
    pool = await get_pool()
    async with pool.acquire() as conn:
        await conn.execute("""
            INSERT INTO agent_logs (session_id,tool_used,tool_input,tool_output,latency_ms)
            VALUES ($1,$2,$3,$4,$5)
        """, session_id, tool, json.dumps(tool_input), tool_output[:1000], latency_ms)