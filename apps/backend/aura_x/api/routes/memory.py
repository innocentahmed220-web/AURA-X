"""Memory routes backed by the local SQLite store."""

from __future__ import annotations

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from aura_x.modules.memory import MemoryRecord, get_memory_service

router = APIRouter(prefix="/memory", tags=["memory"])


class RememberRequest(BaseModel):
    content: str
    tags: str = ""


class MemoryItem(BaseModel):
    id: int
    content: str
    tags: str
    created_at: float

    @classmethod
    def from_record(cls, r: MemoryRecord) -> MemoryItem:
        return cls(id=r.id, content=r.content, tags=r.tags, created_at=r.created_at)


@router.post("", response_model=MemoryItem)
async def remember(request: RememberRequest) -> MemoryItem:
    record = get_memory_service().remember(request.content, request.tags)
    return MemoryItem.from_record(record)


@router.get("", response_model=list[MemoryItem])
async def recent(limit: int = 100) -> list[MemoryItem]:
    return [MemoryItem.from_record(r) for r in get_memory_service().recent(limit)]


@router.get("/search", response_model=list[MemoryItem])
async def search(q: str, limit: int = 20) -> list[MemoryItem]:
    return [MemoryItem.from_record(r) for r in get_memory_service().search(q, limit)]


@router.delete("/{memory_id}")
async def forget(memory_id: int) -> dict[str, bool]:
    deleted = get_memory_service().forget(memory_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Memory not found")
    return {"deleted": True}
