"""Shared API schemas used across multiple routers."""

from __future__ import annotations

from enum import StrEnum

from pydantic import BaseModel, Field


class Status(StrEnum):
    OK = "ok"
    PENDING = "pending"
    NOT_CONFIGURED = "not_configured"
    ERROR = "error"


class ActionResult(BaseModel):
    """Result of a single requested action.

    Reliability principle: never report success when a task did not complete.
    ``status`` must reflect the real outcome.
    """

    status: Status
    message: str
    detail: dict | None = None


class HealthResponse(BaseModel):
    status: Status = Status.OK
    name: str = "AURA-X"
    version: str
    environment: str
    modules: dict[str, str] = Field(default_factory=dict)
