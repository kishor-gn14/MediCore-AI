import os
from dotenv import load_dotenv
load_dotenv()

class Config:
    GROQ_API_KEY      = os.getenv("GROQ_API_KEY", "")
    LLM_MODEL         = os.getenv("LLM_MODEL", "llama-3.3-70b-versatile")
    DATABASE_URL      = os.getenv("DATABASE_URL", "postgresql://postgres:password@localhost:5432/medicore_ai")
    EMBEDDING_MODEL   = os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")
    RERANKER_MODEL    = os.getenv("RERANKER_MODEL", "cross-encoder/ms-marco-MiniLM-L-6-v2")
    NLI_MODEL         = os.getenv("NLI_MODEL", "cross-encoder/nli-deberta-v3-small")
    FAISS_INDEX_PATH  = os.getenv("FAISS_INDEX_PATH", "./data/faiss_index")
    BM25_CORPUS_PATH  = os.getenv("BM25_CORPUS_PATH", "./data/bm25_corpus.pkl")
    TOP_K_RETRIEVAL   = int(os.getenv("TOP_K_RETRIEVAL", "10"))
    TOP_K_RERANK      = int(os.getenv("TOP_K_RERANK", "3"))
    HALLUCINATION_THRESHOLD = float(os.getenv("HALLUCINATION_THRESHOLD", "0.5"))
    APP_HOST          = os.getenv("APP_HOST", "0.0.0.0")
    APP_PORT          = int(os.getenv("APP_PORT", "8000"))

config = Config()