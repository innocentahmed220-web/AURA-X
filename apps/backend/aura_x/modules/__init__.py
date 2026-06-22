"""AURA-X capability modules.

Each module is self-contained and exposes a small service interface so it can be
developed, tested and swapped independently:

- ``llm``        : language model providers (Qwen3, Gemma3) — chat & reasoning.
- ``speech``     : speech-to-text (Whisper) and text-to-speech (Piper).
- ``memory``     : local memory (SQLite) + vector search (ChromaDB / FAISS).
- ``automation`` : browser + GUI automation (Playwright, PyAutoGUI).
- ``desktop``    : OS control — apps, files, clipboard, screenshots.
"""
