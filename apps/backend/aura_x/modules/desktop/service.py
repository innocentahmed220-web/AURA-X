"""Desktop control service.

Safe filesystem helpers are implemented for real (scoped to the user's home
directory). OS-specific actions that require platform integration (launching
apps, clipboard, screenshots) are exposed as interfaces and report
``NOT_CONFIGURED`` until wired per-platform.
"""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from aura_x.core.logging import get_logger
from aura_x.core.schemas import ActionResult, Status

logger = get_logger(__name__)


class PathOutsideHomeError(Exception):
    """Raised when a requested path escapes the user's home directory."""


class DesktopService:
    """File/folder operations plus placeholders for OS-level control."""

    def __init__(self, home: Path | None = None) -> None:
        self.home = (home or Path.home()).resolve()

    def _resolve_safe(self, relative: str) -> Path:
        target = (self.home / relative).resolve()
        if self.home not in target.parents and target != self.home:
            raise PathOutsideHomeError(f"Refusing to operate outside home: {relative}")
        return target

    def create_folder(self, relative_path: str) -> ActionResult:
        target = self._resolve_safe(relative_path)
        target.mkdir(parents=True, exist_ok=True)
        return ActionResult(
            status=Status.OK,
            message=f"Folder ready: {target}",
            detail={"path": str(target)},
        )

    def list_dir(self, relative_path: str = "") -> ActionResult:
        target = self._resolve_safe(relative_path) if relative_path else self.home
        if not target.exists():
            return ActionResult(status=Status.ERROR, message=f"Path not found: {target}")
        entries = sorted(p.name + ("/" if p.is_dir() else "") for p in target.iterdir())
        return ActionResult(
            status=Status.OK,
            message=f"{len(entries)} entries in {target}",
            detail={"path": str(target), "entries": entries},
        )

    # --- OS-level actions (wired per-platform later) ---

    def open_app(self, name: str) -> ActionResult:
        return ActionResult(
            status=Status.NOT_CONFIGURED,
            message="App launching is not configured for this platform yet.",
            detail={"requested": name},
        )

    def screenshot(self) -> ActionResult:
        return ActionResult(
            status=Status.NOT_CONFIGURED,
            message="Screenshot capture is not configured yet (enable the 'automation' extra).",
        )

    def clipboard_read(self) -> ActionResult:
        return ActionResult(
            status=Status.NOT_CONFIGURED,
            message="Clipboard access is not configured yet.",
        )


@lru_cache(maxsize=1)
def get_desktop_service() -> DesktopService:
    logger.info("Initialising Desktop service (filesystem helpers active)")
    return DesktopService()
