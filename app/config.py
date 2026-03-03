import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    API_KEY: str = "test-secret-key"  # In production, use env vars
    MODEL_NAME: str = "paraphrase-multilingual-MiniLM-L12-v2"
    FAISS_INDEX_PATH: str = "faiss.index"
    
    class Config:
        env_file = ".env"

settings = Settings()