.PHONY: setup setup-backend setup-desktop backend desktop check check-backend check-desktop test lint clean

BACKEND := apps/backend
DESKTOP := apps/desktop
PY := $(BACKEND)/.venv/bin

setup: setup-backend setup-desktop

setup-backend:
	cd $(BACKEND) && python -m venv .venv && . .venv/bin/activate && pip install -e ".[dev]"

setup-desktop:
	cd $(DESKTOP) && npm install

backend:
	cd $(BACKEND) && . .venv/bin/activate && python -m aura_x

desktop:
	cd $(DESKTOP) && npm run dev

check: check-backend check-desktop

check-backend:
	cd $(BACKEND) && . .venv/bin/activate && ruff check . && mypy aura_x && pytest

check-desktop:
	cd $(DESKTOP) && npm run lint && npm run typecheck && npm run build

clean:
	rm -rf $(DESKTOP)/dist $(DESKTOP)/dist-electron $(DESKTOP)/release
	find $(BACKEND) -type d -name __pycache__ -prune -exec rm -rf {} +
