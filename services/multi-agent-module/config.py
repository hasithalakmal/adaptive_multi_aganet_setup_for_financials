from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    AGENT_TYPE: str = "claude"
    COMMUNICATION_METHOD: str = "pipeline"
    CLAUDE_API_KEY: Optional[str] = None
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    OLLAMA_MODEL: str = "llama3.2"
    GROQ_API_KEY: Optional[str] = None
    GROQ_MODEL: str = "llama-3.3-70b-versatile"
    FILE_MANAGER_URL: str = "http://localhost:8001"
    DATA_PROCESSOR_URL: str = "http://localhost:8004"
    VALIDATION_SERVICE_URL: str = "http://localhost:8002"
    TRANSFORMATION_SERVICE_URL: str = "http://localhost:8003"
    PORT: int = 8005

    class Config:
        env_file = ".env"


settings = Settings()
