from typing import List

class PDFExtractor:
    def extract(self, path: str) -> str:
        pass

class EmbeddingService:
    def embed(self, texts: List[str]):
        pass

    def embed_query(self, query: str):
        pass

class VectorStore:
    def search(self, query_embedding, k: int = 3):
        pass

class QAService:
    def answer(self, question: str, contexts: List[str]):
        pass