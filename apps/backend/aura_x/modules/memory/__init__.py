"""Local memory: SQLite key/value + notes, with optional vector search."""

from aura_x.modules.memory.service import MemoryService, get_memory_service
from aura_x.modules.memory.store import MemoryRecord

__all__ = ["MemoryService", "MemoryRecord", "get_memory_service"]
