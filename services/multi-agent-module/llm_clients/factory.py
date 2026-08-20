from config import settings
from llm_clients.base_client import BaseLLMClient


def get_llm_client() -> BaseLLMClient:
    agent_type = settings.AGENT_TYPE.lower()

    if agent_type == "claude":
        from llm_clients.claude_client import ClaudeClient
        return ClaudeClient(api_key=settings.CLAUDE_API_KEY)

    if agent_type == "ollama":
        from llm_clients.ollama_client import OllamaClient
        return OllamaClient(base_url=settings.OLLAMA_BASE_URL, model=settings.OLLAMA_MODEL)

    if agent_type == "groq":
        from llm_clients.groq_client import GroqClient
        return GroqClient(api_key=settings.GROQ_API_KEY, model=settings.GROQ_MODEL)

    raise ValueError(f"Unknown AGENT_TYPE: {agent_type}. Expected: claude | ollama | groq")
