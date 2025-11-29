from pydantic_settings import BaseSettings
from typing import Literal
import os

class Settings(BaseSettings):
    ENV: str = "dev"
    PORT: int = 8000
    DATABASE_URL: str = "sqlite+aiosqlite:///./hyperhuman.db"  # Default fallback
    
    LLM_PROVIDER: Literal["openrouter", "huggingface", "local", "gemini"] = "openrouter"
    
    OPENROUTER_API_KEY: str | None = "demo-key"
    OPENROUTER_MODEL: str = "google/gemini-2.0-flash-exp:free"
    
    GEMINI_API_KEY: str | None = None
    GEMINI_MODEL: str = "gemini-2.0-flash-exp"
    
    HF_API_KEY: str | None = None
    HF_MODEL: str = "mistralai/Mistral-7B-Instruct-v0.2"
    
    LOCAL_LLM_BASE_URL: str = "http://localhost:11434/api/generate"
    
    ZOHO_BOT_TOKEN: str | None = "demo_bot_token"
    WEBHOOK_SECRET: str = "demo_secret_123"
    WIDGET_API_TOKEN: str = "secret"
    
    LOG_LEVEL: str = "INFO"

    class Config:
        env_file = ".env"
        env_file_encoding = 'utf-8'
        extra = "ignore"

def get_settings():
    return Settings()
