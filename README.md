# MediCore AI — Intelligent Medical Assistant

> Agentic AI-powered hospital management system with RAG pipeline, LangGraph agents,
> hybrid BM25 + FAISS retrieval, NLI hallucination detection, and a React frontend.

---

## Tech Stack

| Layer | Technology |
|---|---|
| LLM | Groq API — `meta-llama/llama-4-scout-17b-16e-instruct` (free) |
| Agent | LangGraph — multi-node stateful workflow |
| Retrieval | FAISS + BM25 hybrid with cross-encoder reranker |
| Safety | NLI entailment-based hallucination detection |
| Backend | FastAPI + asyncpg + psycopg2 |
| Database | PostgreSQL |
| Embeddings | `all-MiniLM-L6-v2` — runs locally, no API key |
| Frontend | React 18 + Vite + React Router |

---

## Project Structure

```
MediCore-AI/
├── backend/
│   ├── app/
│   │   ├── main.py                  # FastAPI app, all routes
│   │   ├── config.py                # Environment config
│   │   ├── database.py              # Async DB queries (asyncpg)
│   │   ├── database_sync.py         # Sync DB queries (psycopg2, for agent tools)
│   │   ├── agent/
│   │   │   ├── medical_agent.py     # LangGraph graph + chat()
│   │   │   ├── agent_tools.py       # 8 LangChain tools
│   │   │   └── prompts.py           # System prompt
│   │   ├── retrieval/
│   │   │   ├── retrieval_engine.py  # BM25 + FAISS + RRF + reranker
│   │   │   └── chunker.py           # Semantic chunker
│   │   ├── safety/
│   │   │   └── hallucination_detector.py
│   │   └── models/
│   │       └── schemas.py           # Pydantic schemas
│   ├── scripts/
│   │   ├── seed_data.py             # Populate DB with sample data
│   │   └── build_index.py           # Build FAISS + BM25 index
│   ├── sql/
│   │   └── schema.sql               # All CREATE TABLE statements
│   ├── .env.example
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── api/medical.js           # All API calls
│   │   ├── components/
│   │   │   ├── ChatWidget.jsx       # Floating AI chatbot (all pages)
│   │   │   ├── Navbar.jsx
│   │   │   └── Layout.jsx
│   │   └── pages/
│   │       ├── Home.jsx             # Dashboard
│   │       ├── Patients.jsx
│   │       ├── Doctors.jsx
│   │       ├── Appointments.jsx
│   │       └── MedicalRecords.jsx
│   ├── package.json
│   └── vite.config.js
├── docker-compose.yml
├── .gitignore
└── README.md
```

---

## Prerequisites

Make sure the following are installed before starting:

| Tool | Version | Download |
|---|---|---|
| Python | 3.10+ | https://python.org |
| Node.js | 18+ | https://nodejs.org |
| PostgreSQL | 14+ | https://postgresql.org |
| Git | Any | https://git-scm.com |

---

## Setup and Run — Step by Step

### Step 1 — Clone the repository

```bash
git clone https://github.com/kishor-gn14/MediCore-AI.git
cd MediCore-AI
```

### Step 2 — Get a free Groq API key

1. Go to [https://console.groq.com](https://console.groq.com)
2. Sign up (free, no credit card required)
3. Click **API Keys** → **Create API key**
4. Copy the key (starts with `gsk_...`)

---

### Backend Setup

#### Step 3 — Navigate to backend folder

```bash
cd backend
```

#### Step 4 — Create and activate virtual environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python -m venv venv
source venv/bin/activate
```

#### Step 5 — Install Python dependencies

```bash
pip install fastapi "uvicorn[standard]" python-dotenv pydantic asyncpg psycopg2-binary sqlalchemy
pip install langchain langgraph langchain-community langchain-groq langchain-core groq
pip install faiss-cpu rank-bm25 numpy
pip install torch --index-url https://download.pytorch.org/whl/cpu
pip install sentence-transformers transformers
```

#### Step 6 — Configure environment variables

```bash
# Windows
copy .env.example .env

# macOS / Linux
cp .env.example .env
```

Open `.env` and fill in your values:

```env
GROQ_API_KEY=gsk_your_actual_key_here
LLM_MODEL=meta-llama/llama-4-scout-17b-16e-instruct
DATABASE_URL=postgresql://postgres:YOUR_PG_PASSWORD@localhost:5432/medicore_ai
```

#### Step 7 — Create the PostgreSQL database

```bash
psql -U postgres -c "CREATE DATABASE medicore_ai;"
psql -U postgres -d medicore_ai -f sql/schema.sql
```

#### Step 8 — Seed the database with sample data

```bash
python scripts/seed_data.py
```

Expected output:
```
✅ Done!
   Patients    : 10
   Doctors     : 12
   Appointments: 14
   Records     : 8
   Knowledge   : 11 documents
```

#### Step 9 — Build the FAISS + BM25 retrieval index

```bash
python scripts/build_index.py
```

> ⚠️ First run downloads HuggingFace models (~500 MB). Takes 2–5 minutes.

#### Step 10 — Start the backend server

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

Verify it's running:
```bash
curl http://localhost:8000/health
```

Expected:
```json
{"status": "healthy", "service": "medicore-ai", "index_ready": true, "index_chunks": 42}
```

---

### Frontend Setup (new terminal)

#### Step 11 — Navigate to frontend folder

```bash
cd frontend
```

#### Step 12 — Install frontend dependencies

```bash
npm install
```

#### Step 13 — Start the frontend dev server

```bash
npm run dev
```

---

### Step 14 — Open in browser

| Service | URL |
|---|---|
| Frontend | http://localhost:3000 |
| Backend API | http://localhost:8000 |
| Swagger Docs | http://localhost:8000/docs |

---

## Run with Docker (alternative)

```bash
# Copy and fill in .env first
cp backend/.env.example backend/.env
# Edit backend/.env with your GROQ_API_KEY

# Start all services
docker-compose up --build

# Seed data (first time only)
docker-compose exec backend python scripts/seed_data.py
docker-compose exec backend python scripts/build_index.py
```

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/chat` | Main AI chat with session memory |
| `GET` | `/patients` | List all patients |
| `GET` | `/patients/{id}` | Get patient by ID |
| `GET` | `/patients/{id}/appointments` | Patient appointments |
| `GET` | `/patients/{id}/records` | Patient medical records |
| `GET` | `/doctors` | List all doctors |
| `GET` | `/doctors/{id}` | Get doctor by ID |
| `GET` | `/appointments` | All appointments |
| `POST` | `/retrieve` | Direct RAG retrieval test |
| `GET` | `/sessions/{id}/history` | Conversation history |
| `GET` | `/health` | Health check |

---

## AI Agent Tools

| Tool | Trigger | Description |
|---|---|---|
| `lookup_patient` | PAT-001 or name | Patient demographics, allergies, conditions |
| `lookup_doctor` | DOC-001 or department | Doctor details, availability, fees |
| `get_patient_appointments` | PAT-XXX + appointments | Patient's scheduled visits |
| `get_doctor_appointments` | DOC-XXX + schedule | Doctor's patient list |
| `get_medical_records` | PAT-XXX + history | Diagnoses, prescriptions, lab results, vitals |
| `search_medical_knowledge` | Any medical question | Symptoms, diseases, medications, emergencies |
| `check_drug_interaction` | Two drug names | Interaction risk and recommendations |
| `calculate_bmi` | Weight + height | BMI, category, ideal weight range |

---

## Sample Test Queries

```bash
# General medical question
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What are symptoms of diabetes?", "session_id": "test-1"}'

# Patient lookup
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Show details for PAT-001", "session_id": "test-2"}'

# Medical records
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Get medical records for PAT-003", "session_id": "test-3"}'

# Doctor directory
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Find cardiologist doctors", "session_id": "test-4"}'

# BMI calculation
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Calculate BMI for 75kg and 170cm", "session_id": "test-5"}'

# Emergency first aid
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Someone is having a heart attack. What do I do?", "session_id": "test-6"}'
```

---

## Environment Variables Reference

| Variable | Description | Example |
|---|---|---|
| `GROQ_API_KEY` | Free key from console.groq.com | `gsk_xxx...` |
| `LLM_MODEL` | Primary Groq model | `meta-llama/llama-4-scout-17b-16e-instruct` |
| `DATABASE_URL` | PostgreSQL connection string | `postgresql://postgres:pw@localhost:5432/medicore_ai` |
| `EMBEDDING_MODEL` | Local HuggingFace embedding model | `all-MiniLM-L6-v2` |
| `RERANKER_MODEL` | Cross-encoder reranker | `cross-encoder/ms-marco-MiniLM-L-6-v2` |
| `NLI_MODEL` | NLI model for hallucination detection | `cross-encoder/nli-deberta-v3-small` |
| `HALLUCINATION_THRESHOLD` | Confidence gate (0–1) | `0.5` |
| `TOP_K_RETRIEVAL` | Candidates before reranking | `10` |
| `TOP_K_RERANK` | Final results after reranking | `3` |
| `FAISS_INDEX_PATH` | FAISS index save path | `./data/faiss_index` |
| `BM25_CORPUS_PATH` | BM25 corpus save path | `./data/bm25_corpus.pkl` |

---

## Troubleshooting

**`tool_use_failed` error from Groq**
The agent automatically retries with fallback models. If it persists, the primary model may be temporarily degraded. Wait a few minutes and retry.

**`ModuleNotFoundError`**
Run `pip install -r requirements.txt` inside the activated virtual environment.

**PostgreSQL connection refused**
Ensure PostgreSQL is running: `pg_isready -U postgres`

**Index not found on startup**
The server auto-builds the index. If it fails, run `python scripts/build_index.py` manually.

**Groq rate limit (429)**
Free tier has daily token limits. Switch to `llama-3.1-8b-instant` temporarily in `.env` for higher TPM limits.

**Frontend can't reach backend**
Ensure backend is running on port 8000 and `vite.config.js` proxy is set to `http://localhost:8000`.

---

## License

MIT License — free to use, modify, and distribute.