CREATE TABLE IF NOT EXISTS patients (
    id              SERIAL PRIMARY KEY,
    patient_id      VARCHAR(20) UNIQUE NOT NULL,
    full_name       VARCHAR(100) NOT NULL,
    date_of_birth   DATE,
    gender          VARCHAR(10),
    blood_group     VARCHAR(5),
    phone           VARCHAR(15),
    email           VARCHAR(100),
    address         TEXT,
    emergency_contact VARCHAR(100),
    emergency_phone VARCHAR(15),
    allergies       TEXT,
    chronic_conditions TEXT,
    status          VARCHAR(20) DEFAULT 'active',
    registered_at   TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS doctors (
    id              SERIAL PRIMARY KEY,
    doctor_id       VARCHAR(20) UNIQUE NOT NULL,
    full_name       VARCHAR(100) NOT NULL,
    specialization  VARCHAR(100),
    department      VARCHAR(100),
    qualification   VARCHAR(200),
    experience_years INTEGER,
    phone           VARCHAR(15),
    email           VARCHAR(100),
    available_days  VARCHAR(100),
    consultation_fee DECIMAL(8,2),
    status          VARCHAR(20) DEFAULT 'active'
);

CREATE TABLE IF NOT EXISTS appointments (
    id              SERIAL PRIMARY KEY,
    appointment_id  VARCHAR(20) UNIQUE NOT NULL,
    patient_id      VARCHAR(20) REFERENCES patients(patient_id),
    doctor_id       VARCHAR(20) REFERENCES doctors(doctor_id),
    appointment_date DATE,
    appointment_time TIME,
    department      VARCHAR(100),
    reason          TEXT,
    status          VARCHAR(20) DEFAULT 'scheduled',
    notes           TEXT,
    created_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS medical_records (
    id              SERIAL PRIMARY KEY,
    record_id       VARCHAR(20) UNIQUE NOT NULL,
    patient_id      VARCHAR(20) REFERENCES patients(patient_id),
    doctor_id       VARCHAR(20) REFERENCES doctors(doctor_id),
    visit_date      DATE,
    diagnosis       TEXT,
    symptoms        TEXT,
    prescription    TEXT,
    lab_results     TEXT,
    vitals          JSONB,
    follow_up_date  DATE,
    notes           TEXT,
    created_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS medical_knowledge (
    id              SERIAL PRIMARY KEY,
    category        VARCHAR(100),
    title           VARCHAR(200),
    content         TEXT,
    tags            VARCHAR(200),
    created_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS conversation_history (
    id              SERIAL PRIMARY KEY,
    session_id      VARCHAR(100) NOT NULL,
    user_message    TEXT,
    bot_response    TEXT,
    retrieved_context TEXT,
    confidence_score DECIMAL(4,3),
    flagged         BOOLEAN DEFAULT FALSE,
    created_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS agent_logs (
    id              SERIAL PRIMARY KEY,
    session_id      VARCHAR(100),
    tool_used       VARCHAR(100),
    tool_input      JSONB,
    tool_output     TEXT,
    latency_ms      INTEGER,
    created_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_patients_name    ON patients(LOWER(full_name));
CREATE INDEX IF NOT EXISTS idx_appointments_pid ON appointments(patient_id);
CREATE INDEX IF NOT EXISTS idx_appointments_did ON appointments(doctor_id);
CREATE INDEX IF NOT EXISTS idx_records_pid      ON medical_records(patient_id);
CREATE INDEX IF NOT EXISTS idx_conv_session     ON conversation_history(session_id, created_at);