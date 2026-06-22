"""SQLite-backed memory store.

This is a real, dependency-free implementation (Python stdlib ``sqlite3``) so the
skeleton has working persistence. Vector/semantic search (ChromaDB + FAISS) is
layered on top later via the optional ``memory`` extra.
"""

from __future__ import annotations

import sqlite3
import time
from dataclasses import dataclass
from pathlib import Path


@dataclass
class MemoryRecord:
    id: int
    content: str
    tags: str
    created_at: float


class MemoryStore:
    """Append-and-search memory backed by a local SQLite database."""

    def __init__(self, db_path: Path) -> None:
        self.db_path = db_path
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _init_db(self) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS memories (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    content TEXT NOT NULL,
                    tags TEXT NOT NULL DEFAULT '',
                    created_at REAL NOT NULL
                )
                """
            )

    def add(self, content: str, tags: str = "") -> MemoryRecord:
        created_at = time.time()
        with self._connect() as conn:
            cur = conn.execute(
                "INSERT INTO memories (content, tags, created_at) VALUES (?, ?, ?)",
                (content, tags, created_at),
            )
            row_id = cur.lastrowid
            assert row_id is not None
            return MemoryRecord(id=row_id, content=content, tags=tags, created_at=created_at)

    def list_all(self, limit: int = 100) -> list[MemoryRecord]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT * FROM memories ORDER BY created_at DESC LIMIT ?",
                (limit,),
            ).fetchall()
        return [self._to_record(r) for r in rows]

    def search(self, query: str, limit: int = 20) -> list[MemoryRecord]:
        """Keyword search. Semantic search is added with the 'memory' extra."""
        like = f"%{query}%"
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT * FROM memories
                WHERE content LIKE ? OR tags LIKE ?
                ORDER BY created_at DESC LIMIT ?
                """,
                (like, like, limit),
            ).fetchall()
        return [self._to_record(r) for r in rows]

    def delete(self, memory_id: int) -> bool:
        with self._connect() as conn:
            cur = conn.execute("DELETE FROM memories WHERE id = ?", (memory_id,))
            return cur.rowcount > 0

    def clear(self) -> int:
        with self._connect() as conn:
            cur = conn.execute("DELETE FROM memories")
            return cur.rowcount

    @staticmethod
    def _to_record(row: sqlite3.Row) -> MemoryRecord:
        return MemoryRecord(
            id=row["id"],
            content=row["content"],
            tags=row["tags"],
            created_at=row["created_at"],
        )
