import anthropic
from llm_clients.base_client import BaseLLMClient, LLMResponse


class ClaudeClient(BaseLLMClient):
    def __init__(self, api_key: str, model: str = "claude-sonnet-4-6", label: str = None):
        self._client = anthropic.Anthropic(api_key=api_key)
        self._model = model
        self._label = label

    @property
    def model_name(self) -> str:
        return self._label or "claude"

    def complete(self, system_prompt: str, user_message: str) -> LLMResponse:
        message = self._client.messages.create(
            model=self._model,
            max_tokens=4096,
            system=system_prompt,
            messages=[{"role": "user", "content": user_message}],
        )
        return LLMResponse(
            text=message.content[0].text,
            tokens_in=message.usage.input_tokens,
            tokens_out=message.usage.output_tokens,
            model=self._model,
        )
