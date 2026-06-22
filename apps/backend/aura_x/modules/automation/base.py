"""Automation interfaces for browser and GUI backends."""

from __future__ import annotations

from abc import ABC, abstractmethod

from aura_x.core.schemas import ActionResult


class BrowserAutomation(ABC):
    """Browser automation backend (e.g. Playwright)."""

    name: str = "base-browser"

    @property
    @abstractmethod
    def is_available(self) -> bool: ...

    @abstractmethod
    async def open_url(self, url: str) -> ActionResult: ...

    @abstractmethod
    async def search(self, engine: str, query: str) -> ActionResult: ...


class GuiAutomation(ABC):
    """Desktop GUI automation backend (e.g. PyAutoGUI)."""

    name: str = "base-gui"

    @property
    @abstractmethod
    def is_available(self) -> bool: ...

    @abstractmethod
    async def type_text(self, text: str) -> ActionResult: ...

    @abstractmethod
    async def hotkey(self, *keys: str) -> ActionResult: ...
