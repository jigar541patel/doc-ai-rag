import faiss
import numpy as np
from domain.interfaces import VectorStore

class FAISSStore(VectorStore):
    def __init__(self, embeddings):
        self.dim = len(embeddings[0])
        self.index = faiss.IndexFlatL2(self.dim)
        self.index.add(np.array(embeddings))

    def search(self, query_embedding, k=3):
        D, I = self.index.search(query_embedding, k)
        return I[0]