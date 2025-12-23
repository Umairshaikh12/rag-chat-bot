from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    # Database settings
    neon_database_url: str
    
    # Qdrant settings
    qdrant_api_key: Optional[str] = None
    qdrant_endpoint: str
    
    # Cohere settings
    cohere_api_key: str
    
    # Security settings
    secret_key: str
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    
    # Application settings
    debug: bool = False
    app_name: str = "RAG Chatbot API"
    version: str = "1.0.0"
    
    class Config:
        env_file = ".env"


settings = Settings()