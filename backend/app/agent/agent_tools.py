import time
import logging
from langchain.tools import tool
from app.database_sync import (
    sync_get_patient_by_id, sync_get_patients_by_name,
    sync_get_doctor_by_id, sync_get_doctors_by_department,
    sync_get_appointments_by_patient, sync_get_records_by_patient,
    sync_log_agent_action, _fetchall
)
from app.retrieval.retrieval_engine import retrieval_engine

logger = logging.getLogger(__name__)
_session_id = "default"

def set_session(sid: str):
    global _session_id
    _session_id = sid


@tool
def lookup_patient(query: str) -> str:
    """
    Look up a patient by patient ID (PAT-001) or by full name.
    Returns demographics, blood group, allergies, chronic conditions.
    """
    t0 = time.time()
    if query.upper().startswith("PAT-"):
        patient = sync_get_patient_by_id(query)
        results = [patient] if patient else []
    else:
        results = sync_get_patients_by_name(query)
    ms = int((time.time() - t0) * 1000)

    if not results:
        result = f"No patient found for '{query}'."
    else:
        lines = []
        for p in results:
            lines.append(
                f"Patient ID    : {p['patient_id']}\n"
                f"Name          : {p['full_name']}\n"
                f"DOB           : {p['date_of_birth']} | Gender: {p['gender']}\n"
                f"Blood Group   : {p['blood_group']}\n"
                f"Phone         : {p['phone']}\n"
                f"Allergies     : {p['allergies'] or 'None recorded'}\n"
                f"Conditions    : {p['chronic_conditions'] or 'None recorded'}\n"
                f"Status        : {p['status'].upper()}"
            )
        result = "\n\n---\n\n".join(lines)

    sync_log_agent_action(_session_id, "lookup_patient", {"query": query}, result, ms)
    return result


@tool
def lookup_doctor(query: str) -> str:
    """
    Look up a doctor by doctor ID (DOC-001) or by department name.
    Returns name, specialization, qualification, availability, consultation fee.
    """
    t0 = time.time()
    if query.upper().startswith("DOC-"):
        doctor = sync_get_doctor_by_id(query)
        results = [doctor] if doctor else []
    else:
        results = sync_get_doctors_by_department(query)
    ms = int((time.time() - t0) * 1000)

    if not results:
        result = f"No doctor found for '{query}'."
    else:
        lines = []
        for d in results:
            lines.append(
                f"Doctor ID     : {d['doctor_id']}\n"
                f"Name          : Dr. {d['full_name']}\n"
                f"Specialization: {d['specialization']}\n"
                f"Department    : {d['department']}\n"
                f"Qualification : {d['qualification']}\n"
                f"Experience    : {d['experience_years']} years\n"
                f"Available     : {d['available_days']}\n"
                f"Consult Fee   : Rs.{d['consultation_fee']:,.0f}\n"
                f"Phone         : {d['phone']}"
            )
        result = "\n\n---\n\n".join(lines)

    sync_log_agent_action(_session_id, "lookup_doctor", {"query": query}, result, ms)
    return result


@tool
def get_patient_appointments(patient_id: str) -> str:
    """
    Get all appointments for a patient using their patient ID.
    Input format: PAT-001, PAT-002, etc.
    Returns appointment dates, doctors, reasons, and status.
    """
    t0 = time.time()
    appointments = sync_get_appointments_by_patient(patient_id.strip().upper())
    ms = int((time.time() - t0) * 1000)

    if not appointments:
        result = f"No appointments found for patient '{patient_id}'."
    else:
        lines = [f"Appointments for {patient_id.upper()} ({len(appointments)} total):"]
        for a in appointments:
            lines.append(
                f"\n  Appointment : {a['appointment_id']}\n"
                f"  Date        : {a['appointment_date']} at {str(a['appointment_time'])[:5]}\n"
                f"  Doctor      : Dr. {a['doctor_name']} ({a['specialization']})\n"
                f"  Reason      : {a['reason']}\n"
                f"  Status      : {a['status'].upper()}\n"
                f"  Notes       : {a['notes'] or 'None'}"
            )
        result = "\n".join(lines)

    sync_log_agent_action(_session_id, "get_patient_appointments",
                          {"patient_id": patient_id}, result, ms)
    return result


@tool
def get_doctor_appointments(doctor_id: str) -> str:
    """
    Get all appointments scheduled for a doctor using their doctor ID.
    Input format: DOC-001, DOC-002, etc.
    Returns patient names, dates, reasons, and appointment status.
    """
    t0 = time.time()
    appointments = _fetchall("""
        SELECT a.*, p.full_name as patient_name
        FROM appointments a
        JOIN patients p ON a.patient_id = p.patient_id
        WHERE a.doctor_id = %s ORDER BY a.appointment_date DESC
    """, doctor_id.strip().upper())
    ms = int((time.time() - t0) * 1000)

    if not appointments:
        result = f"No appointments found for doctor '{doctor_id}'."
    else:
        lines = [f"Appointments for {doctor_id.upper()} ({len(appointments)} total):"]
        for a in appointments:
            lines.append(
                f"\n  Appointment : {a['appointment_id']}\n"
                f"  Date        : {a['appointment_date']} at {str(a['appointment_time'])[:5]}\n"
                f"  Patient     : {a['patient_name']}\n"
                f"  Reason      : {a['reason']}\n"
                f"  Status      : {a['status'].upper()}\n"
                f"  Notes       : {a['notes'] or 'None'}"
            )
        result = "\n".join(lines)

    sync_log_agent_action(_session_id, "get_doctor_appointments",
                          {"doctor_id": doctor_id}, result, ms)
    return result


@tool
def get_medical_records(patient_id: str) -> str:
    """
    Get full medical history for a patient using their patient ID.
    Input format: PAT-001, PAT-002, etc.
    Returns diagnoses, prescriptions, lab results, vitals, follow-up dates.
    """
    t0 = time.time()
    records = sync_get_records_by_patient(patient_id.strip().upper())
    ms = int((time.time() - t0) * 1000)

    if not records:
        result = f"No medical records found for patient '{patient_id}'."
    else:
        lines = [f"Medical Records for {patient_id.upper()} ({len(records)} visits):"]
        for r in records:
            vitals = r.get("vitals") or {}
            if vitals:
                vitals_str = (
                    f"BP: {vitals.get('bp', 'N/A')} | "
                    f"HR: {vitals.get('hr', 'N/A')} bpm | "
                    f"Temp: {vitals.get('temp', 'N/A')}C | "
                    f"SpO2: {vitals.get('spo2', 'N/A')}%"
                )
            else:
                vitals_str = "Not recorded"

            lines.append(
                f"\n  Record      : {r['record_id']} | Visit: {r['visit_date']}\n"
                f"  Doctor      : Dr. {r['doctor_name']} ({r['specialization']})\n"
                f"  Symptoms    : {r['symptoms']}\n"
                f"  Diagnosis   : {r['diagnosis']}\n"
                f"  Vitals      : {vitals_str}\n"
                f"  Prescription: {r['prescription']}\n"
                f"  Lab Results : {r['lab_results'] or 'None'}\n"
                f"  Follow-up   : {r['follow_up_date'] or 'Not scheduled'}\n"
                f"  Notes       : {r['notes'] or 'None'}"
            )
        result = "\n".join(lines)

    sync_log_agent_action(_session_id, "get_medical_records",
                          {"patient_id": patient_id}, result, ms)
    return result


@tool
def search_medical_knowledge(query: str) -> str:
    """
    Search the medical knowledge base using a natural language query.
    Use for questions about symptoms, diseases, treatments, medications,
    lab values, nutrition, emergency care, and medical procedures.
    Input: a plain English question or topic to search.
    """
    t0 = time.time()
    results = retrieval_engine.retrieve(query)
    ms = int((time.time() - t0) * 1000)

    if not results:
        result = "No relevant medical information found for that query."
    else:
        parts = []
        for i, r in enumerate(results, 1):
            m = r["metadata"]
            # Trim each chunk to 600 chars to keep token count manageable
            text = r["text"][:600] + ("..." if len(r["text"]) > 600 else "")
            parts.append(
                f"[Source {i} | {m['title']} | Score: {r['score']:.2f}]\n{text}"
            )
        result = "\n\n---\n\n".join(parts)

    sync_log_agent_action(_session_id, "search_medical_knowledge",
                          {"query": query}, result[:300], ms)
    return result


@tool
def check_drug_interaction(drugs: str) -> str:
    """
    Check for potential interactions between medications.
    Input: two drug names separated by a comma, e.g. "aspirin, warfarin"
    Returns known interaction risks and recommendations.
    """
    t0 = time.time()
    parts = [d.strip() for d in drugs.split(",")]
    drug1 = parts[0] if len(parts) > 0 else drugs
    drug2 = parts[1] if len(parts) > 1 else ""

    query = f"drug interaction {drug1} {drug2}".strip()
    results = retrieval_engine.retrieve(query)
    ms = int((time.time() - t0) * 1000)

    if not results or not drug2:
        result = (
            f"No specific interaction data found for '{drugs}' in our knowledge base.\n"
            f"Please consult your doctor or pharmacist before combining medications."
        )
    else:
        result = (
            f"Drug Interaction Check: {drug1.title()} + {drug2.title()}\n\n"
            + "\n\n".join([r["text"] for r in results])
            + "\n\nAlways consult your doctor or pharmacist before combining medications."
        )

    sync_log_agent_action(_session_id, "check_drug_interaction",
                          {"drugs": drugs}, result[:300], ms)
    return result


@tool
def calculate_bmi(weight_and_height: str) -> str:
    """
    Calculate Body Mass Index (BMI) and health category.
    Input: weight in kg and height in cm separated by a comma, e.g. "70, 175"
    Returns BMI value, health category, ideal weight range, and advice.
    """
    t0 = time.time()
    try:
        parts   = [p.strip() for p in weight_and_height.split(",")]
        weight  = float(parts[0])
        height  = float(parts[1])
    except (ValueError, IndexError):
        return "Invalid input. Please provide weight and height as: '70, 175' (kg, cm)"

    height_m = height / 100
    bmi      = weight / (height_m ** 2)

    if bmi < 18.5:
        category = "Underweight"
        advice   = "Consider increasing caloric intake with nutrient-dense foods."
    elif bmi < 25.0:
        category = "Normal weight"
        advice   = "Maintain your healthy lifestyle with balanced diet and regular exercise."
    elif bmi < 30.0:
        category = "Overweight"
        advice   = "Consider moderate calorie reduction and increased physical activity."
    elif bmi < 35.0:
        category = "Obese Class I"
        advice   = "Consult a doctor for a structured weight management plan."
    elif bmi < 40.0:
        category = "Obese Class II"
        advice   = "Medical supervision recommended for weight management."
    else:
        category = "Obese Class III"
        advice   = "Urgent medical consultation strongly recommended."

    ideal_min = round(18.5 * height_m ** 2, 1)
    ideal_max = round(24.9 * height_m ** 2, 1)

    result = (
        f"BMI Calculation\n"
        f"Weight       : {weight} kg\n"
        f"Height       : {height} cm\n"
        f"BMI          : {bmi:.1f}\n"
        f"Category     : {category}\n"
        f"Ideal Weight : {ideal_min} kg to {ideal_max} kg for your height\n"
        f"Advice       : {advice}\n"
        f"Note: BMI is a screening tool. Consult a doctor for complete assessment."
    )

    sync_log_agent_action(_session_id, "calculate_bmi",
                          {"input": weight_and_height}, result, 0)
    return result


MEDICAL_TOOLS = [
    lookup_patient,
    lookup_doctor,
    get_patient_appointments,
    get_doctor_appointments,
    get_medical_records,
    search_medical_knowledge,
    check_drug_interaction,
    calculate_bmi,
]