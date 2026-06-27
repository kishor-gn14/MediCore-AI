import json
import logging
import psycopg2
import psycopg2.extras
from typing import Optional, List, Dict
from app.config import config

logger = logging.getLogger(__name__)

def _conn():
    return psycopg2.connect(config.DATABASE_URL)

def _fetchone(sql, *params) -> Optional[Dict]:
    with _conn() as conn:
        with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
            cur.execute(sql, params)
            row = cur.fetchone()
            return dict(row) if row else None

def _fetchall(sql, *params) -> List[Dict]:
    with _conn() as conn:
        with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
            cur.execute(sql, params)
            return [dict(r) for r in cur.fetchall()]

def _execute(sql, *params):
    with _conn() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, params)
        conn.commit()

def sync_get_patient_by_id(pid: str) -> Optional[Dict]:
    return _fetchone("SELECT * FROM patients WHERE patient_id=%s", pid.upper())

def sync_get_patients_by_name(name: str) -> List[Dict]:
    return _fetchall("SELECT * FROM patients WHERE LOWER(full_name) LIKE LOWER(%s)", f"%{name}%")

def sync_get_doctor_by_id(did: str) -> Optional[Dict]:
    return _fetchone("SELECT * FROM doctors WHERE doctor_id=%s", did.upper())

def sync_get_doctors_by_department(dept: str) -> List[Dict]:
    return _fetchall(
        "SELECT * FROM doctors WHERE LOWER(department) LIKE LOWER(%s) AND status='active'",
        f"%{dept}%")

def sync_get_appointments_by_patient(pid: str) -> List[Dict]:
    return _fetchall("""
        SELECT a.*, d.full_name as doctor_name, d.specialization
        FROM appointments a JOIN doctors d ON a.doctor_id=d.doctor_id
        WHERE a.patient_id=%s ORDER BY a.appointment_date DESC
    """, pid.upper())

def sync_get_records_by_patient(pid: str) -> List[Dict]:
    return _fetchall("""
        SELECT r.*, d.full_name as doctor_name, d.specialization
        FROM medical_records r JOIN doctors d ON r.doctor_id=d.doctor_id
        WHERE r.patient_id=%s ORDER BY r.visit_date DESC
    """, pid.upper())

def sync_log_agent_action(session_id, tool, tool_input, tool_output, latency_ms):
    try:
        _execute("""
            INSERT INTO agent_logs (session_id,tool_used,tool_input,tool_output,latency_ms)
            VALUES (%s,%s,%s,%s,%s)
        """, session_id, tool, json.dumps(tool_input), tool_output[:1000], latency_ms)
    except Exception as e:
        logger.warning("Log failed: %s", e)