from pydantic import BaseModel
from typing import Optional, Any


class AgentConfigOut(BaseModel):
    agent_type: str
    communication_method: str
    ollama_base_url: str
    ollama_model: str
    groq_model: str


class AgentConfigUpdate(BaseModel):
    agent_type: Optional[str] = None         # claude | ollama | groq
    communication_method: Optional[str] = None  # pipeline | centralized_planner | peer_to_peer
    claude_api_key: Optional[str] = None
    ollama_base_url: Optional[str] = None
    ollama_model: Optional[str] = None
    groq_api_key: Optional[str] = None
    groq_model: Optional[str] = None


class IngestRequest(BaseModel):
    supplier_batch_id: int
    version_id: int
    supplier_id: int
    country: str


class IngestJobStatus(BaseModel):
    job_id: str
    status: str       # PENDING | RUNNING | COMPLETED | FAILED
    result: Optional[Any] = None
    error: Optional[str] = None
