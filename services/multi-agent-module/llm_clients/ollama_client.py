import ollama as ollama_sdk
from llm_clients.base_client import BaseLLMClient


class OllamaClient(BaseLLMClient):
    def __init__(self, base_url: str, model: str):
        self._client = ollama_sdk.Client(host=base_url)
        self._model = model

    def complete(self, system_prompt: str, user_message: str) -> str:
        response = self._client.chat(
            model=self._model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message},
            ],
        )
        return response["message"]["content"]
