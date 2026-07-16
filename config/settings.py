import os
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "Compliance Auditor API"
    debug_mode: bool = True
    
    # Redis configuration for Celery
    redis_url: str = "redis://localhost:6379/0"
    
    # Storage configuration
    upload_dir: str = "data/blob_storage/local"
    
    # Vector DB (Qdrant Server URL)
    qdrant_url: str = "http://localhost:6333"
    collection_name: str = "compliance_docs"
    
    # Embedding Model Configuration
    embedding_model: str = "all-MiniLM-L6-v2" # lightweight local model
    
    # LLM Configuration
    celery_result_backend: str = "redis://localhost:6379/0"
    model_reasoning: str = "llama-3.3-70b-versatile"
    model_function_calling: str = "llama-3.3-70b-versatile"
    model_text_to_text: str = "llama-3.3-70b-versatile"
    ai_api_key: str = "sk-placeholder"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

settings = Settings()
os.makedirs(settings.upload_dir, exist_ok=True)
