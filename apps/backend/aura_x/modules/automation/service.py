"""Automation service with unconfigured placeholder backends.

The skeleton does not perform real automation. Backends report
``is_available = False`` and return a ``NOT_CONFIGURED`` result instead of
silently doing nothing — consistent with the reliability principle of never
claiming a task succeeded when it did not.
"""

from __future__ import annotations

from functools import lru_cache

from aura_x.core.logging import get_logger
from aura_x.core.schemas import ActionResult, Status
from aura_x.modules.automation.base import BrowserAutomation, GuiAutomation

logger = get_logger(__name__)


def _not_configured(what: str, extra: str) -> ActionResult:
    return ActionResult(
        status=Status.NOT_CONFIGURED,
        message=f"{what} is not configured.",
        detail={"hint": f"Install the 'automation' extra and enable {extra}."},
    )


class UnconfiguredBrowser(BrowserAutomation):
    name = "playwright(unconfigured)"

    @property
    def is_available(self) -> bool:
        return False

    async def open_url(self, url: str) -> ActionResult:
        return _not_configured("Browser automation", "Playwright")

    async def search(self, engine: str, query: str) -> ActionResult:
        return _not_configured("Browser automation", "Playwright")


class UnconfiguredGui(GuiAutomation):
    name = "pyautogui(unconfigured)"

    @property
    def is_available(self) -> bool:
        return False

    async def type_text(self, text: str) -> ActionResult:
        return _not_configured("GUI automation", "PyAutoGUI")

    async def hotkey(self, *keys: str) -> ActionResult:
        return _not_configured("GUI automation", "PyAutoGUI")


class AutomationService:
    def __init__(
        self,
        browser: BrowserAutomation | None = None,
        gui: GuiAutomation | None = None,
    ) -> None:
        self.browser = browser or UnconfiguredBrowser()
        self.gui = gui or UnconfiguredGui()

    @property
    def is_available(self) -> bool:
        return self.browser.is_available or self.gui.is_available


@lru_cache(maxsize=1)
def get_automation_service() -> AutomationService:
    logger.info("Initialising Automation service (unconfigured placeholders)")
    return AutomationService()
