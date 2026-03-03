import faiss
import numpy as np
import pickle
import os
from app.config import settings

class VectorStore:
    def __init__(self):
        self.dimension = 384  # Matches MiniLM-L12-v2
        self.index = faiss.IndexFlatL2(self.dimension)
        self.documents = []
        self.load_index()
    
    def load_index(self):
        if os.path.exists(settings.FAISS_INDEX_PATH):
            self.index = faiss.read_index(settings.FAISS_INDEX_PATH)
            with open("docs.pkl", "rb") as f:
                self.documents = pickle.load(f)
    
    def save_index(self):
        faiss.write_index(self.index, settings.FAISS_INDEX_PATH)
        with open("docs.pkl", "wb") as f:
            pickle.dump(self.documents, f)
    
    def add_document(self, embedding: np.ndarray, content: str, language: str):
        self.index.add(embedding.reshape(1, -1))
        self.documents.append({"content": content, "language": language})
        self.save_index()
    
    def search(self, query_embedding: np.ndarray, top_k: int = 3):
        if self.index.ntotal == 0:
            return []
        scores, indices = self.index.search(query_embedding.reshape(1, -1), top_k)
        results = []
        for i, idx in enumerate(indices[0]):
            if idx < len(self.documents):
                results.append({
                    "content": self.documents[idx]["content"],
                    "score": float(scores[0][i]),
                    "language": self.documents[idx]["language"]
                })
        return results

vector_store = VectorStore()