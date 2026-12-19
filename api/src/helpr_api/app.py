"""FastAPI application factory."""

import logging

from fastapi import FastAPI

logger = logging.getLogger(__name__)


def create_app() -> FastAPI:
    app = FastAPI(title="Helpr API")

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    logger.debug("app created")
    return app


app = create_app()
