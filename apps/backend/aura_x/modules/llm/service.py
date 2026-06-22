"""LLM service and a no-op echo provider used until real models are wired."""

from __future__ import annotations

from collections.abc import AsyncIterator
from functools import lru_cache

from aura_x.config import settings
from aura_x.core.logging import get_logger
from aura_x.modules.llm.base import ChatMessage, LLMProvider

logger = get_logger(__name__)


class EchoProvider(LLMProvider):
    """Placeholder provider.

    It does NOT call any model. It returns a deterministic, clearly-labelled
    placeholder so the end-to-end pipeline can be exercised without pretending a
    real model answered.
    """

    name = "echo"

    @property
    def is_available(self) -> bool:
        return False

    async def complete(self, messages: list[ChatMessage]) -> str:
        last_user = next(
            (m.content for m in reversed(messages) if m.role == "user"),
            "",
        )
        return (
            f"[AURA-X placeholder — no model loaded] You said: {last_user!r}. "
            f"Configure '{settings.llm_model}' to enable real responses."
        )

    async def stream(self, messages: list[ChatMessage]) -> AsyncIterator[str]:
        text = await self.complete(messages)
        for token in text.split(" "):
            yield token + " "


class LLMService:
    """Routes chat requests to the active provider with fallback support."""

    def __init__(self, provider: LLMProvider | None = None) -> None:
        self.provider = provider or EchoProvider()

    @property
    def is_available(self) -> bool:
        return self.provider.is_available

    async def chat(self, messages: list[ChatMessage]) -> str:
        return await self.provider.complete(messages)

    async def stream_chat(self, messages: list[ChatMessage]) -> AsyncIterator[str]:
        async for chunk in self.provider.stream(messages):
            yield chunk


@lru_cache(maxsize=1)
def get_llm_service() -> LLMService:
    logger.info("Initialising LLM service (provider=echo placeholder)")
    return LLMService()
