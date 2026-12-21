"""FastAPI application factory."""

import logging
import os

from fastapi import FastAPI

logger = logging.getLogger(__name__)

LOG_FORMAT = "%(asctime)s %(levelname)s %(name)s: %(message)s"


def configure_logging() -> None:
    """Set the helpr_api log level from LOG_LEVEL (default INFO).

    An unknown level raises ValueError rather than falling back silently.
    """
    level = os.environ.get("LOG_LEVEL", "INFO").upper()
    logging.basicConfig(format=LOG_FORMAT)
    logging.getLogger("helpr_api").setLevel(level)


def create_app() -> FastAPI:
    configure_logging()
    app = FastAPI(title="Helpr API")

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    logger.debug("app created")
    return app


app = create_app()
