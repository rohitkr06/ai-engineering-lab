"""Logging configuration."""

import logging
import sys


def setup_logging(log_level: str) -> None:
    """Configure root logger once at application startup."""
    level = getattr(logging, log_level.upper(), logging.INFO)

    logging.basicConfig(
        level=level,
        format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        handlers=[logging.StreamHandler(sys.stdout)],
        force=True,
    )

    logging.getLogger(__name__).info("Logging configured at %s level", log_level.upper())
