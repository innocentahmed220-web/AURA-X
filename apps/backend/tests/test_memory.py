from __future__ import annotations

from pathlib import Path

from aura_x.modules.memory.store import MemoryStore


def test_memory_store_crud(tmp_path: Path) -> None:
    store = MemoryStore(tmp_path / "mem.sqlite3")

    rec = store.add("Boss likes Motu Patlu", tags="preferences")
    assert rec.id > 0

    assert len(store.list_all()) == 1
    assert store.search("motu")[0].content == "Boss likes Motu Patlu"
    assert store.search("nothing") == []

    assert store.delete(rec.id) is True
    assert store.list_all() == []


def test_memory_clear(tmp_path: Path) -> None:
    store = MemoryStore(tmp_path / "mem.sqlite3")
    store.add("a")
    store.add("b")
    assert store.clear() == 2
    assert store.list_all() == []
