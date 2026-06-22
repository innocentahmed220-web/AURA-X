"""Application configuration.

Settings are loaded from environment variables (prefixed with ``AURA_X_``) and an
optional ``.env`` file. All defaults are safe for local development.
"""

from __future__ import annotations

from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

# Local, user-owned data lives under the user's home directory by default so that
# memories and personal data remain on the local machine (privacy by default).
DEFAULT_DATA_DIR = Path.home() / ".aura-x"


class Settings(BaseSettings):
    """Runtime configuration for the AURA-X backend."""

    model_config = SettingsConfigDict(
        env_prefix="AURA_X_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "AURA-X"
    environment: str = "development"
    host: str = "127.0.0.1"
    port: int = 8000

    # CORS origins allowed to call the backend (the Electron renderer in dev).
    cors_origins: list[str] = Field(
        default_factory=lambda: [
            "http://localhost:5173",
            "http://127.0.0.1:5173",
            "app://.",
        ]
    )

    # Local data directory for SQLite / vector stores.
    data_dir: Path = DEFAULT_DATA_DIR

    # Default languages the assistant understands (Urdu + English).
    languages: list[str] = Field(default_factory=lambda: ["ur", "en"])

    # Model identifiers (not loaded in the skeleton — wired in a later phase).
    llm_model: str = "qwen3"
    llm_fallback_model: str = "gemma3"
    stt_model: str = "whisper"
    tts_model: str = "piper"

    def ensure_dirs(self) -> None:
        """Create on-disk directories required at runtime."""
        self.data_dir.mkdir(parents=True, exist_ok=True)


settings = Settings()
