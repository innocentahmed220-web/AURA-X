# AURA-X Roadmap

The scaffold establishes interfaces and working skeletons. Subsequent phases
wire real implementations behind the existing contracts.

## Phase 0 — Scaffold (this PR)

- [x] Monorepo structure (`apps/backend`, `apps/desktop`, `docs`, CI)
- [x] FastAPI app with `chat`, `voice`, `memory`, `automation`, `system` routes
- [x] Capability module interfaces + placeholder providers
- [x] Working SQLite memory store and safe filesystem helpers
- [x] Electron + React + Tailwind UI shell with live backend health
- [x] Lint / typecheck / test + CI

## Phase 1 — Intelligence

- [ ] Wire Qwen3 (primary) and Gemma3 (fallback) via the `LLMProvider` interface
- [ ] Streaming chat responses (SSE / WebSocket) to the renderer
- [ ] Tool/function calling to route commands to capability modules

## Phase 2 — Voice

- [ ] Whisper STT integration + microphone capture in the renderer
- [ ] Piper TTS playback
- [ ] Wake words ("Hey AURA-X" / "AURA-X") and continuous conversation mode

## Phase 3 — Memory

- [ ] Embeddings + ChromaDB / FAISS semantic search
- [ ] Encryption at rest
- [ ] User-facing memory management UI

## Phase 4 — Desktop & automation

- [ ] App launching, clipboard, screenshots per platform (Windows first)
- [ ] Playwright browser automation (open, search, navigate)
- [ ] PyAutoGUI GUI control with safety confirmations

## Phase 5 — Packaging

- [ ] electron-builder installers (Windows)
- [ ] Bundled backend process management
- [ ] Auto-update
