from sentence_transformers import SentenceTransformer
from domain.interfaces import EmbeddingService

class SentenceTransformerService(EmbeddingService):
    def __init__(self):
        self.model = SentenceTransformer('all-MiniLM-L6-v2')

    def embed(self, texts):
        return self.model.encode(texts)

    def embed_query(self, query):
        return self.model.encode([query])