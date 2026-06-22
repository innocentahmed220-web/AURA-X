"""AURA-X API routers."""

from fastapi import APIRouter

from aura_x.api.routes import automation, chat, memory, system, voice

api_router = APIRouter()
api_router.include_router(system.router)
api_router.include_router(chat.router)
api_router.include_router(voice.router)
api_router.include_router(memory.router)
api_router.include_router(automation.router)

__all__ = ["api_router"]
