"""System & identity routes."""

from __future__ import annotations

from fastapi import APIRouter

from aura_x import CREATOR, __version__
from aura_x.config import settings
from aura_x.core.schemas import HealthResponse, Status
from aura_x.modules.automation import get_automation_service
from aura_x.modules.llm import get_llm_service
from aura_x.modules.speech import get_speech_service

router = APIRouter(tags=["system"])


@router.get("/health", response_model=HealthResponse)
async def health() -> HealthResponse:
    """Report service health and per-module readiness."""
    return HealthResponse(
        status=Status.OK,
        version=__version__,
        environment=settings.environment,
        modules={
            "llm": "ready" if get_llm_service().is_available else "placeholder",
            "speech": "ready" if get_speech_service().is_available else "placeholder",
            "memory": "ready",
            "automation": "ready" if get_automation_service().is_available else "placeholder",
        },
    )


@router.get("/identity")
async def identity() -> dict[str, str]:
    """Assistant identity (per the AURA-X master specification)."""
    return {
        "name": settings.app_name,
        "creator": CREATOR,
        "owner": CREATOR,
        "tagline": "My creator and boss is MR. Ahmed Raza.",
    }
