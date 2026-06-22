# AURA-X

> Desktop AI assistant — created and owned by **MR. Ahmed Raza**.

AURA-X understands voice and text commands (Urdu + English) and performs desktop
tasks accurately, safely, and efficiently. This repository is a **modular
monorepo scaffold**: the full architecture and interfaces are in place, with
working skeletons for every subsystem. Heavy AI models are intentionally **not
wired yet** — they plug into the existing module interfaces.

## Monorepo layout

```
aura-x/
├── apps/
│   ├── backend/     Python + FastAPI services (LLM, speech, memory, automation, desktop)
│   └── desktop/     Electron + React + Tailwind client
├── docs/            Architecture & roadmap
└── .github/         CI workflows
```

## Architecture

| Layer       | Technology                                  | Status in scaffold        |
| ----------- | ------------------------------------------- | ------------------------- |
| Frontend    | Electron + React + Tailwind + Vite          | Working UI shell          |
| Backend     | Python + FastAPI                            | Working API + modules     |
| LLM         | Qwen3 / Gemma3 (provider interface)         | Placeholder provider      |
| Speech      | Whisper (STT) + Piper (TTS)                 | Interfaces only           |
| Memory      | SQLite (+ ChromaDB / FAISS optional)        | SQLite working            |
| Automation  | Playwright (browser) + PyAutoGUI (GUI)      | Interfaces only           |
| Desktop     | apps · files · clipboard · screenshots      | Filesystem helpers working|

See [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) and
[`docs/ROADMAP.md`](docs/ROADMAP.md).

## Quick start

Prerequisites: Python ≥ 3.11, Node ≥ 20.

```bash
# 1. Backend
cd apps/backend
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
aura-x                       # http://127.0.0.1:8000  (docs at /docs)

# 2. Frontend (new terminal)
cd apps/desktop
npm install
npm run dev                  # launches Vite + Electron
```

Or use the Makefile from the repo root:

```bash
make setup      # install backend + frontend deps
make backend    # run FastAPI
make desktop    # run Electron app
make check      # lint + typecheck + tests for both apps
```

## Reliability & privacy principles

- Never reports a task as done when it was not — unconfigured capabilities
  return an explicit `not_configured` status instead of pretending to succeed.
- All memories and personal data stay on the local machine by default
  (`~/.aura-x`). No cloud storage without explicit configuration.

## License

MIT © Ahmed Raza
