from typing import List, Dict

class SemanticChunker:
    def __init__(self, chunk_size: int = 300):
        self.chunk_size = chunk_size

    def chunk(self, text: str, title: str, category: str, tags: str) -> List[Dict]:
        paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
        chunks, current = [], ""
        for para in paragraphs:
            if len(current.split()) + len(para.split()) < self.chunk_size:
                current = (current + " " + para).strip()
            else:
                if current:
                    chunks.append({"text": current, "title": title,
                                   "category": category, "tags": tags})
                current = para
        if current:
            chunks.append({"text": current, "title": title,
                           "category": category, "tags": tags})
        return chunks