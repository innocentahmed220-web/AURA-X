"""Speech interfaces for STT and TTS engines."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class Transcript:
    text: str
    language: str | None = None


class SpeechToText(ABC):
    """Abstract speech-to-text engine (e.g. Whisper)."""

    name: str = "base-stt"

    @property
    @abstractmethod
    def is_available(self) -> bool: ...

    @abstractmethod
    async def transcribe(self, audio: bytes, *, language: str | None = None) -> Transcript:
        """Transcribe raw audio bytes into text."""


class TextToSpeech(ABC):
    """Abstract text-to-speech engine (e.g. Piper)."""

    name: str = "base-tts"

    @property
    @abstractmethod
    def is_available(self) -> bool: ...

    @abstractmethod
    async def synthesize(self, text: str, *, language: str | None = None) -> bytes:
        """Synthesize speech audio (WAV bytes) from text."""
