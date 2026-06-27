import os, pickle, logging
from typing import List, Dict, Optional
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer, CrossEncoder
from rank_bm25 import BM25Okapi
from app.config import config
from app.retrieval.chunker import SemanticChunker
from app.database import get_all_knowledge_docs

logger = logging.getLogger(__name__)

class HybridRetrievalEngine:
    def __init__(self):
        logger.info("Loading embedding model: %s", config.EMBEDDING_MODEL)
        self.embedder  = SentenceTransformer(config.EMBEDDING_MODEL)
        logger.info("Loading reranker: %s", config.RERANKER_MODEL)
        self.reranker  = CrossEncoder(config.RERANKER_MODEL)
        self.chunker   = SemanticChunker(chunk_size=300)
        self.faiss_index = None
        self.bm25        = None
        self.corpus:      List[str]  = []
        self.corpus_meta: List[Dict] = []
        self.is_built = False

    async def build_index(self):
        logger.info("Building medical knowledge index...")
        docs = await get_all_knowledge_docs()
        self.corpus, self.corpus_meta = [], []
        for doc in docs:
            chunks = self.chunker.chunk(doc["content"], doc["title"],
                                        doc["category"], doc.get("tags",""))
            for c in chunks:
                self.corpus.append(c["text"])
                self.corpus_meta.append(c)
        logger.info("Total chunks: %d", len(self.corpus))
        tokenized = [t.lower().split() for t in self.corpus]
        self.bm25  = BM25Okapi(tokenized)
        embeddings = self.embedder.encode(self.corpus, show_progress_bar=True,
                                          convert_to_numpy=True).astype("float32")
        faiss.normalize_L2(embeddings)
        self.faiss_index = faiss.IndexFlatIP(embeddings.shape[1])
        self.faiss_index.add(embeddings)
        os.makedirs(os.path.dirname(config.FAISS_INDEX_PATH) or ".", exist_ok=True)
        faiss.write_index(self.faiss_index, config.FAISS_INDEX_PATH)
        with open(config.BM25_CORPUS_PATH, "wb") as f:
            pickle.dump({"bm25": self.bm25, "corpus": self.corpus,
                         "meta": self.corpus_meta}, f)
        self.is_built = True
        logger.info("Medical index saved.")

    def load_index(self) -> bool:
        try:
            if os.path.exists(config.FAISS_INDEX_PATH) and \
               os.path.exists(config.BM25_CORPUS_PATH):
                self.faiss_index = faiss.read_index(config.FAISS_INDEX_PATH)
                with open(config.BM25_CORPUS_PATH, "rb") as f:
                    data = pickle.load(f)
                self.bm25        = data["bm25"]
                self.corpus      = data["corpus"]
                self.corpus_meta = data["meta"]
                self.is_built    = True
                logger.info("Medical index loaded: %d chunks", len(self.corpus))
                return True
        except Exception as e:
            logger.warning("Could not load index: %s", e)
        return False

    def retrieve(self, query: str, category_filter: Optional[str] = None,
                 top_k: Optional[int] = None) -> List[Dict]:
        if not self.is_built:
            return []
        top_k    = top_k or config.TOP_K_RETRIEVAL
        rerank_k = config.TOP_K_RERANK
        k_rrf    = 60

        bm25_scores  = self.bm25.get_scores(query.lower().split())
        bm25_top     = np.argsort(bm25_scores)[::-1][:top_k].tolist()

        q_emb = self.embedder.encode([query], convert_to_numpy=True).astype("float32")
        faiss.normalize_L2(q_emb)
        _, faiss_idx = self.faiss_index.search(q_emb, top_k)
        faiss_top    = [i for i in faiss_idx[0].tolist() if i >= 0]

        rrf: Dict[int, float] = {}
        for rank, idx in enumerate(bm25_top):
            rrf[idx] = rrf.get(idx, 0.0) + 1.0 / (k_rrf + rank + 1)
        for rank, idx in enumerate(faiss_top):
            rrf[idx] = rrf.get(idx, 0.0) + 1.0 / (k_rrf + rank + 1)

        merged = sorted(rrf, key=lambda i: rrf[i], reverse=True)[:top_k]

        if category_filter:
            filtered = [i for i in merged
                        if self.corpus_meta[i].get("category","").lower() == category_filter.lower()]
            merged = filtered or merged

        pairs  = [(query, self.corpus[i]) for i in merged]
        scores = self.reranker.predict(pairs)
        ranked = sorted(zip(merged, scores.tolist()),
                        key=lambda x: x[1], reverse=True)[:rerank_k]

        return [{"text": self.corpus[idx], "score": score,
                 "metadata": self.corpus_meta[idx]} for idx, score in ranked]

retrieval_engine = HybridRetrievalEngine()