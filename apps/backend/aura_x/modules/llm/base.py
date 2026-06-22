"""LLM provider interface.

Concrete providers (Qwen3, Gemma3, or remote APIs) implement :class:`LLMProvider`.
No model is loaded in the skeleton.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import AsyncIterator
from dataclasses import dataclass
from typing import Literal

Role = Literal["system", "user", "assistant"]


@dataclass
class ChatMessage:
    role: Role
    content: str


class LLMProvider(ABC):
    """Abstract chat-capable language model provider."""

    name: str = "base"

    @property
    @abstractmethod
    def is_available(self) -> bool:
        """Whether the underlying model/runtime is loaded and ready."""

    @abstractmethod
    async def complete(self, messages: list[ChatMessage]) -> str:
        """Return a single completion for the given conversation."""

    @abstractmethod
    def stream(self, messages: list[ChatMessage]) -> AsyncIterator[str]:
        """Yield completion tokens/chunks for the given conversation."""
