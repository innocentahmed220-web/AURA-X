"""Console entrypoint: run the AURA-X backend with uvicorn."""

from __future__ import annotations

import uvicorn

from aura_x.config import settings


def main() -> None:
    uvicorn.run(
        "aura_x.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.environment == "development",
    )


if __name__ == "__main__":
    main()
