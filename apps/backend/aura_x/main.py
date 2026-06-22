"""FastAPI application factory for the AURA-X backend."""

from __future__ import annotations

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from aura_x import __version__
from aura_x.api.routes import api_router
from aura_x.config import settings
from aura_x.core.logging import get_logger

logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    settings.ensure_dirs()
    logger.info("AURA-X backend starting (env=%s)", settings.environment)
    yield
    logger.info("AURA-X backend shutting down")


def create_app() -> FastAPI:
    app = FastAPI(
        title="AURA-X Backend",
        version=__version__,
        summary="Backend services for the AURA-X desktop AI assistant.",
        lifespan=lifespan,
    )
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.include_router(api_router)
    return app


app = create_app()
