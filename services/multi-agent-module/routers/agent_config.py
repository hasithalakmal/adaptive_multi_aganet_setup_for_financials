from fastapi import APIRouter
from config import settings
from schemas import AgentConfigOut, AgentConfigUpdate

router = APIRouter()


@router.get("/config", response_model=AgentConfigOut, tags=["config"])
def get_config():
    return AgentConfigOut(
        agent_type=settings.AGENT_TYPE,
        communication_method=settings.COMMUNICATION_METHOD,
        ollama_base_url=settings.OLLAMA_BASE_URL,
        ollama_model=settings.OLLAMA_MODEL,
        groq_model=settings.GROQ_MODEL,
    )


@router.put("/config", response_model=AgentConfigOut, tags=["config"])
def update_config(body: AgentConfigUpdate):
    # Runtime config update (in-memory; persists until restart)
    if body.agent_type is not None:
        settings.AGENT_TYPE = body.agent_type
    if body.communication_method is not None:
        settings.COMMUNICATION_METHOD = body.communication_method
    if body.claude_api_key is not None:
        settings.CLAUDE_API_KEY = body.claude_api_key
    if body.ollama_base_url is not None:
        settings.OLLAMA_BASE_URL = body.ollama_base_url
    if body.ollama_model is not None:
        settings.OLLAMA_MODEL = body.ollama_model
    if body.groq_api_key is not None:
        settings.GROQ_API_KEY = body.groq_api_key
    if body.groq_model is not None:
        settings.GROQ_MODEL = body.groq_model

    return AgentConfigOut(
        agent_type=settings.AGENT_TYPE,
        communication_method=settings.COMMUNICATION_METHOD,
        ollama_base_url=settings.OLLAMA_BASE_URL,
        ollama_model=settings.OLLAMA_MODEL,
        groq_model=settings.GROQ_MODEL,
    )
