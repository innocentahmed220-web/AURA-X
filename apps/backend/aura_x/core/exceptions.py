"""Shared exception types for AURA-X."""

from __future__ import annotations


class AuraXError(Exception):
    """Base class for all AURA-X errors."""


class CapabilityNotConfigured(AuraXError):
    """Raised when a capability (model, automation backend) is not yet wired.

    The skeleton ships module interfaces without heavy dependencies. Routes that
    depend on those dependencies raise this so the API can return a clear,
    actionable message instead of pretending the task completed.
    """
