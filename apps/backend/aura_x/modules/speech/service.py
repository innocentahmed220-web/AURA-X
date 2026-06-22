"""Speech service wiring STT/TTS engines (placeholders until models are added)."""

from __future__ import annotations

from functools import lru_cache

from aura_x.core.exceptions import CapabilityNotConfigured
from aura_x.core.logging import get_logger
from aura_x.modules.speech.base import SpeechToText, TextToSpeech, Transcript

logger = get_logger(__name__)


class UnconfiguredSTT(SpeechToText):
    name = "whisper(unconfigured)"

    @property
    def is_available(self) -> bool:
        return False

    async def transcribe(self, audio: bytes, *, language: str | None = None) -> Transcript:
        raise CapabilityNotConfigured(
            "Speech-to-text is not configured. Install the 'speech' extra and load Whisper."
        )


class UnconfiguredTTS(TextToSpeech):
    name = "piper(unconfigured)"

    @property
    def is_available(self) -> bool:
        return False

    async def synthesize(self, text: str, *, language: str | None = None) -> bytes:
        raise CapabilityNotConfigured(
            "Text-to-speech is not configured. Install the 'speech' extra and load Piper."
        )


class SpeechService:
    def __init__(
        self,
        stt: SpeechToText | None = None,
        tts: TextToSpeech | None = None,
    ) -> None:
        self.stt = stt or UnconfiguredSTT()
        self.tts = tts or UnconfiguredTTS()

    @property
    def is_available(self) -> bool:
        return self.stt.is_available and self.tts.is_available


@lru_cache(maxsize=1)
def get_speech_service() -> SpeechService:
    logger.info("Initialising Speech service (STT/TTS unconfigured placeholders)")
    return SpeechService()
