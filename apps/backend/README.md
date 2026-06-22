# AURA-X Backend

FastAPI services for the AURA-X desktop AI assistant.

## Setup

```bash
cd apps/backend
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

## Run

```bash
aura-x                 # or: python -m aura_x
# serves on http://127.0.0.1:8000 (docs at /docs)
```

## Test / lint

```bash
pytest
ruff check .
mypy aura_x
```

## Optional capabilities

Heavy dependencies are opt-in extras and are **not** required for the skeleton:

```bash
pip install -e ".[ai]"          # transformers, torch (Qwen3 / Gemma3)
pip install -e ".[speech]"      # whisper, piper
pip install -e ".[memory]"      # chromadb, faiss
pip install -e ".[automation]"  # pyautogui, playwright
```

## Layout

```
aura_x/
  main.py            FastAPI app factory
  config.py          settings (env: AURA_X_*)
  api/routes/        chat, voice, memory, automation, system
  modules/
    llm/             Qwen3 / Gemma3 providers (placeholder)
    speech/          Whisper STT + Piper TTS (placeholder)
    memory/          SQLite store (working) + vector search (optional)
    automation/      Playwright + PyAutoGUI (placeholder)
    desktop/         files/folders (working) + apps/screenshots (placeholder)
  core/              logging, schemas, exceptions
```
