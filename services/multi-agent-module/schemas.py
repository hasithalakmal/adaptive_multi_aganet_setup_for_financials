from pydantic import BaseModel
from typing import Optional, Any


class AgentConfigOut(BaseModel):
    agent_type: str
    communication_method: str
    ollama_base_url: str
    ollama_model: str
    groq_model: str


class AgentConfigUpdate(BaseModel):
    agent_type: Optional[str] = None
    communication_method: Optional[str] = None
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
    agent_type: Optional[str] = None           # overrides env AGENT_TYPE (provider)
    model: Optional[str] = None                 # overrides provider default model id
    model_label: Optional[str] = None           # stable label for cost + dashboard
    communication_method: Optional[str] = None  # overrides env COMMUNICATION_METHOD
    supplier_code: str = ""                     # needed for DB writes


class IngestJobStatus(BaseModel):
    job_id: str
    status: str                               # PENDING | RUNNING | COMPLETED | FAILED
    result: Optional[Any] = None
    error: Optional[str] = None
    total_tokens_in: Optional[int] = None
    total_tokens_out: Optional[int] = None
    estimated_cost_usd: Optional[float] = None
    duration_ms: Optional[int] = None
