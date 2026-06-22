---
name: testing-aura-x
description: Run and test the AURA-X desktop assistant (FastAPI backend + Electron/React renderer) end-to-end. Use when verifying UI or API changes in apps/backend or apps/desktop.
---

# Testing AURA-X end-to-end

Monorepo: `apps/backend` (Python/FastAPI) + `apps/desktop` (Electron + React + Tailwind + Vite). The Electron renderer is the same React app served by Vite, so for fast UI testing run the Vite dev server in a browser instead of launching Electron (Electron needs a display and adds no coverage for HTTP-driven flows).

## Start the services
```bash
# Backend (terminal 1)
cd apps/backend && python -m venv .venv && . .venv/bin/activate && pip install -e ".[dev]"
python -m uvicorn aura_x.main:app --host 127.0.0.1 --port 8000   # docs at /docs

# Renderer (terminal 2) — browser-testable UI
cd apps/desktop && npm install
npm run dev:renderer    # http://localhost:5173  (use this for browser testing)
# Full Electron app: npm run dev
```
The renderer hardcodes the backend at `http://127.0.0.1:8000` (`src/lib/api.ts`). `index.html` CSP only allows connect-src to that origin + localhost:8000, so keep the backend on port 8000.

## Golden-path test (browser at localhost:5173)
1. Load the page. The footer `StatusBar` polls `/health` every 5s.
   - PASS: green dot + "Backend online · v<version>", chips `Memory: Ready` (green), `Llm/Speech/Automation: Placeholder` (amber).
   - BROKEN signal: red dot "Backend offline" (backend down or api client broken).
2. Type a command in the chat box (e.g. `Open YouTube`) + Enter.
   - PASS: assistant bubble contains `[AURA-X placeholder — no model loaded] You said: '<your text>'` (placeholder because no model is wired).
   - BROKEN signal: bubble reads "Boss, I could not reach the backend." (the catch branch — chat→backend wiring failed).

## Notes
- Capabilities are intentionally stubs in the scaffold: `llm`/`speech`/`automation` return placeholder/`not_configured`; `memory` (SQLite) and `desktop` folder create/list are real. Do not treat placeholder replies as failures.
- Quick backend smoke without the UI:
  `curl localhost:8000/health`, `curl localhost:8000/identity`, `curl -X POST localhost:8000/chat -H 'Content-Type: application/json' -d '{"messages":[{"role":"user","content":"hi"}]}'`.
- Local data (SQLite memory) lives at `~/.aura-x`; delete it to reset state between runs.
- Checks: backend `ruff check . && mypy aura_x && pytest`; desktop `npm run lint && npm run typecheck && npm run build`.

## Devin Secrets Needed
None. Everything runs locally with no external credentials.
