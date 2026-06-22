"""Chat / reasoning routes backed by the LLM service."""

from __future__ import annotations

from fastapi import APIRouter
from pydantic import BaseModel

from aura_x.modules.llm import ChatMessage, get_llm_service

router = APIRouter(prefix="/chat", tags=["chat"])


class ChatTurn(BaseModel):
    role: str = "user"
    content: str


class ChatRequest(BaseModel):
    messages: list[ChatTurn]


class ChatResponse(BaseModel):
    reply: str
    model_available: bool


@router.post("", response_model=ChatResponse)
async def chat(request: ChatRequest) -> ChatResponse:
    service = get_llm_service()
    messages = [ChatMessage(role=t.role, content=t.content) for t in request.messages]  # type: ignore[arg-type]
    reply = await service.chat(messages)
    return ChatResponse(reply=reply, model_available=service.is_available)
