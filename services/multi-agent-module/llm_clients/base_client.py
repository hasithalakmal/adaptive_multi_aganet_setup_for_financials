from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class LLMResponse:
    text: str
    tokens_in: int = 0
    tokens_out: int = 0
    model: str = ""


class BaseLLMClient(ABC):
    @abstractmethod
    def complete(self, system_prompt: str, user_message: str) -> LLMResponse:
        """Send a prompt and return LLMResponse with text and token usage."""

    @property
    @abstractmethod
    def model_name(self) -> str:
        """Short identifier: claude | groq | ollama"""
