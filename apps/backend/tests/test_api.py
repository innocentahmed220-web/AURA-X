from __future__ import annotations

from fastapi.testclient import TestClient

from aura_x.main import create_app

client = TestClient(create_app())


def test_health() -> None:
    resp = client.get("/health")
    assert resp.status_code == 200
    body = resp.json()
    assert body["name"] == "AURA-X"
    assert body["status"] == "ok"
    assert "llm" in body["modules"]


def test_identity() -> None:
    resp = client.get("/identity")
    assert resp.status_code == 200
    assert resp.json()["creator"] == "MR. Ahmed Raza"


def test_chat_placeholder() -> None:
    resp = client.post("/chat", json={"messages": [{"role": "user", "content": "hello"}]})
    assert resp.status_code == 200
    body = resp.json()
    assert body["model_available"] is False
    assert "hello" in body["reply"]


def test_voice_transcribe_not_configured() -> None:
    resp = client.post("/voice/transcribe", files={"file": ("a.wav", b"\x00\x01", "audio/wav")})
    assert resp.status_code == 503
