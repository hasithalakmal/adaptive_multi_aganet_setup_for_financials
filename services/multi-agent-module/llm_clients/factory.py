from typing import Optional
from config import settings
from llm_clients.base_client import BaseLLMClient


def get_llm_client(
    agent_type: Optional[str] = None,
    claude_api_key: Optional[str] = None,
    groq_api_key: Optional[str] = None,
    model: Optional[str] = None,
    model_label: Optional[str] = None,
) -> BaseLLMClient:
    """Build an LLM client.

    agent_type  — provider: claude | ollama | groq
    model       — overrides the provider's default model id (e.g. two Groq models)
    model_label — stable label for cost lookup + dashboard (e.g. gpt-oss-20b)
    """
    resolved_type = (agent_type or settings.AGENT_TYPE).lower()

    if resolved_type == "claude":
        from llm_clients.claude_client import ClaudeClient
        return ClaudeClient(
            api_key=claude_api_key or settings.CLAUDE_API_KEY,
            label=model_label,
        )

    if resolved_type == "ollama":
        from llm_clients.ollama_client import OllamaClient
        return OllamaClient(
            base_url=settings.OLLAMA_BASE_URL,
            model=model or settings.OLLAMA_MODEL,
            label=model_label,
        )

    if resolved_type == "groq":
        from llm_clients.groq_client import GroqClient
        return GroqClient(
            api_key=groq_api_key or settings.GROQ_API_KEY,
            model=model or settings.GROQ_MODEL,
            label=model_label,
        )

    raise ValueError(f"Unknown agent_type: {resolved_type}. Expected: claude | ollama | groq")
