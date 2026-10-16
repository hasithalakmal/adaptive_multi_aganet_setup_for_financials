import ollama as ollama_sdk
from llm_clients.base_client import BaseLLMClient, LLMResponse


class OllamaClient(BaseLLMClient):
    def __init__(self, base_url: str, model: str, label: str = None):
        self._client = ollama_sdk.Client(host=base_url)
        self._model = model
        self._label = label

    @property
    def model_name(self) -> str:
        return self._label or "ollama"

    def complete(self, system_prompt: str, user_message: str) -> LLMResponse:
        response = self._client.chat(
            model=self._model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message},
            ],
        )
        if isinstance(response, dict):
            text = response["message"]["content"]
            usage = response.get("usage", {})
            tokens_in = usage.get("prompt_tokens", 0) if isinstance(usage, dict) else 0
            tokens_out = usage.get("completion_tokens", 0) if isinstance(usage, dict) else 0
        else:
            text = response.message.content
            usage = getattr(response, "usage", None)
            tokens_in = getattr(usage, "prompt_tokens", 0) if usage else 0
            tokens_out = getattr(usage, "completion_tokens", 0) if usage else 0
        return LLMResponse(text=text, tokens_in=tokens_in, tokens_out=tokens_out, model=self._model)
