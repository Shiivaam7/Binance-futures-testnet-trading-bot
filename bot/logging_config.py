"""Centralized logging configuration for the trading bot."""

import logging
from pathlib import Path


LOG_FILE = Path(__file__).resolve().parents[1] / "logs" / "trading.log"


def configure_logging() -> logging.Logger:
    """Configure a structured logger for the application."""
    LOG_FILE.parent.mkdir(exist_ok=True)

    logger = logging.getLogger("trading_bot")
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)
    logger.propagate = False

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(module)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    file_handler = logging.FileHandler(LOG_FILE)
    file_handler.setFormatter(formatter)

    stream_handler = logging.StreamHandler()
    stream_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(stream_handler)

    return logger


logger = configure_logging()
