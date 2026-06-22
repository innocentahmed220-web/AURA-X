"""Voice routes: speech-to-text and text-to-speech."""

from __future__ import annotations

from fastapi import APIRouter, HTTPException, UploadFile
from pydantic import BaseModel

from aura_x.core.exceptions import CapabilityNotConfigured
from aura_x.modules.speech import get_speech_service

router = APIRouter(prefix="/voice", tags=["voice"])


class TranscribeResponse(BaseModel):
    text: str
    language: str | None = None


class SynthesizeRequest(BaseModel):
    text: str
    language: str | None = None


@router.post("/transcribe", response_model=TranscribeResponse)
async def transcribe(file: UploadFile, language: str | None = None) -> TranscribeResponse:
    service = get_speech_service()
    audio = await file.read()
    try:
        result = await service.stt.transcribe(audio, language=language)
    except CapabilityNotConfigured as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    return TranscribeResponse(text=result.text, language=result.language)


@router.post("/synthesize")
async def synthesize(request: SynthesizeRequest) -> dict[str, str]:
    service = get_speech_service()
    try:
        await service.tts.synthesize(request.text, language=request.language)
    except CapabilityNotConfigured as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    return {"status": "ok"}
