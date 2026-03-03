from sentence_transformers import SentenceTransformer
from langdetect import detect
from app.config import settings

class EmbeddingService:
    def __init__(self):
        self.model = SentenceTransformer(settings.MODEL_NAME)
    
    def detect_language(self, text: str) -> str:
        try:
            return detect(text)
        except:
            return "unknown"
    
    def generate_embedding(self, text: str):
        return self.model.encode([text], convert_to_numpy=True)[0]

embedding_service = EmbeddingService()