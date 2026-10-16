import re
import time
from groq import Groq
from groq import RateLimitError
from llm_clients.base_client import BaseLLMClient, LLMResponse

_RETRY_WAIT_PATTERN = re.compile(r"try again in ([\d.]+)s")
_MAX_RETRIES = 4


class GroqClient(BaseLLMClient):
    def __init__(self, api_key: str, model: str, label: str = None):
        self._client = Groq(api_key=api_key)
        self._model = model
        self._label = label

    @property
    def model_name(self) -> str:
        # Label distinguishes two Groq models (gpt-oss-20b vs qwen3.8-27b)
        # for cost lookup and dashboard reporting; falls back to "groq".
        return self._label or "groq"

    def complete(self, system_prompt: str, user_message: str) -> LLMResponse:
        # gpt-oss reasoning models sometimes emit only reasoning tokens (empty
        # content) at default effort; "low" makes them answer directly, which is
        # more reliable for our structured-JSON tasks and cheaper.
        extra = {}
        if "gpt-oss" in self._model:
            extra["extra_body"] = {"reasoning_effort": "low"}

        for attempt in range(_MAX_RETRIES):
            try:
                response = self._client.chat.completions.create(
                    model=self._model,
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_message},
                    ],
                    max_tokens=2000,
                    **extra,
                )
                usage = response.usage
                return LLMResponse(
                    text=response.choices[0].message.content or "",
                    tokens_in=usage.prompt_tokens if usage else 0,
                    tokens_out=usage.completion_tokens if usage else 0,
                    model=self._model,
                )
            except RateLimitError as e:
                if attempt >= _MAX_RETRIES - 1:
                    raise
                msg = str(e)
                m = _RETRY_WAIT_PATTERN.search(msg)
                wait = float(m.group(1)) + 2 if m else 15.0
                time.sleep(wait)
        raise RuntimeError("Groq retries exhausted")
