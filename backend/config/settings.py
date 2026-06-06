import os
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List

class Settings(BaseSettings):
    # API Meta
    API_TITLE: str = "Enhanced Medicine Recommendation System"
    API_VERSION: str = "1.0.0"
    API_DESCRIPTION: str = "AI-driven medical recommendation and triage system."
    
    # Server Configuration
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    DEBUG: bool = False
    CORS_ORIGINS_STR: str = "http://localhost:3000,http://localhost:8080"
    
    # LLM Config
    LLM_PROVIDER: str = "GROQ"
    GOOGLE_API_KEY: str | None = None
    OPENAI_API_KEY: str | None = None
    GROQ_API_KEY: str | None = None
    GOOGLE_MODEL: str = "gemini-2.0-flash"
    OPENAI_MODEL: str = "gpt-4-turbo"
    GROQ_MODEL: str = "qwen/qwen3-32b"
    TEMPERATURE: float = 0.3
    MAX_TOKENS: int = 2000
    
    # RAG Config
    VECTOR_DB_TYPE: str = "faiss"
    EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"
    FAISS_INDEX_PATH: str = "./data/faiss_index"
    CHUNK_SIZE: int = 500
    OVERLAP: int = 50
    
    # DB Config
    MONGODB_URL: str = "mongodb://localhost:27017"
    DATABASE_NAME: str = "medicine_recommendation_db"
    
    # Medical Safety Thresholds
    CONFIDENCE_THRESHOLD: float = 0.3
    CRITICAL_SYMPTOMS_STR: str = "chest pain,difficulty breathing,severe headache,seizures"
    
    # Features
    ENABLE_VOICE_INPUT: bool = False
    ENABLE_MULTI_LANGUAGE: bool = False
    ENABLE_USER_HISTORY: bool = True
    ENABLE_EMERGENCY_DETECTION: bool = True

    @property
    def CORS_ORIGINS(self) -> List[str]:
        return [origin.strip() for origin in self.CORS_ORIGINS_STR.split(",") if origin.strip()]

    # Pydantic V2 configuration to read .env and ignore any extra variables
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()