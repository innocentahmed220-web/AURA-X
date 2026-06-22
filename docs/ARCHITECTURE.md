# AURA-X Architecture

AURA-X is split into two deployable apps plus a set of independent capability
modules. Every module exposes a small service interface so it can be developed,
tested, and replaced in isolation.

```
┌─────────────────────────────────────────────────────────┐
│                    Electron Desktop App                   │
│              React + Tailwind renderer (UI)               │
│  Chat · Voice · Memory panel · Status · Settings          │
└───────────────────────────┬─────────────────────────────┘
                            │ HTTP (localhost:8000)
┌───────────────────────────▼─────────────────────────────┐
│                     FastAPI Backend                       │
│   /chat  /voice  /memory  /automation  /system            │
├───────────────────────────────────────────────────────── ┤
│  Capability modules (aura_x.modules.*)                    │
│  ┌────────┐ ┌─────────┐ ┌────────┐ ┌────────────┐ ┌──────┐│
│  │  llm   │ │ speech  │ │ memory │ │ automation │ │desktop││
│  │Qwen3/  │ │Whisper/ │ │SQLite+ │ │Playwright/ │ │files/ ││
│  │Gemma3  │ │Piper    │ │vectors │ │PyAutoGUI   │ │apps   ││
│  └────────┘ └─────────┘ └────────┘ └────────────┘ └──────┘│
└──────────────────────────────────────────────────────────┘
```

## Module contracts

| Module       | Service                | Key interface                                   |
| ------------ | ---------------------- | ----------------------------------------------- |
| `llm`        | `LLMService`           | `LLMProvider.complete()` / `.stream()`          |
| `speech`     | `SpeechService`        | `SpeechToText.transcribe()` / `TextToSpeech.synthesize()` |
| `memory`     | `MemoryService`        | `MemoryStore` (SQLite) CRUD + search            |
| `automation` | `AutomationService`    | `BrowserAutomation` / `GuiAutomation`           |
| `desktop`    | `DesktopService`       | filesystem helpers + OS actions                 |

Each service is obtained through a cached `get_*_service()` factory, which makes
dependency injection and test overrides straightforward.

## Design rules

1. **No fabricated actions.** Unconfigured capabilities return an explicit
   `not_configured` status (or HTTP 503) rather than silently no-op'ing.
2. **Local-first privacy.** Memory and personal data persist under `~/.aura-x`.
3. **Optional heavy deps.** Models and automation backends are installed via
   extras (`ai`, `speech`, `memory`, `automation`) so the core stays light.
4. **Bilingual.** Urdu + English are first-class; the UI input and LLM prompts
   are language-agnostic.
