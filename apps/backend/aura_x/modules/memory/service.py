"""Memory service exposing the local store to the API layer."""

from __future__ import annotations

from functools import lru_cache

from aura_x.config import settings
from aura_x.core.logging import get_logger
from aura_x.modules.memory.store import MemoryRecord, MemoryStore

logger = get_logger(__name__)


class MemoryService:
    def __init__(self, store: MemoryStore) -> None:
        self.store = store

    def remember(self, content: str, tags: str = "") -> MemoryRecord:
        return self.store.add(content, tags)

    def recent(self, limit: int = 100) -> list[MemoryRecord]:
        return self.store.list_all(limit)

    def search(self, query: str, limit: int = 20) -> list[MemoryRecord]:
        return self.store.search(query, limit)

    def forget(self, memory_id: int) -> bool:
        return self.store.delete(memory_id)

    def forget_all(self) -> int:
        return self.store.clear()


@lru_cache(maxsize=1)
def get_memory_service() -> MemoryService:
    settings.ensure_dirs()
    db_path = settings.data_dir / "memory.sqlite3"
    logger.info("Initialising Memory service (sqlite=%s)", db_path)
    return MemoryService(MemoryStore(db_path))
