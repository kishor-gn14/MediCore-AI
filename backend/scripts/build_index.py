import asyncio, sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from app.retrieval.retrieval_engine import retrieval_engine

async def main():
    print("Building MediCore AI medical knowledge index...")
    await retrieval_engine.build_index()
    print(f"Done — {len(retrieval_engine.corpus)} chunks indexed.")

if __name__ == "__main__":
    asyncio.run(main())