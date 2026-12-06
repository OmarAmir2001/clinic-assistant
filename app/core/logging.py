import logging
import sys

import structlog

from app.core.enums import LogFormat, LogLevel


def setup_logging(level: LogLevel, log_format: LogFormat) -> None:
    """Send every log line to one place, in one format."""
    # Libraries (openai, httpx, ...) use Python's logging module: they only report warnings and errors
    logging.basicConfig(
        level=logging.WARNING,
        format="%(asctime)s | %(levelname)-7s | %(name)s | %(message)s",
        datefmt="%H:%M:%S",
        stream=sys.stderr,
    )

    # Our own code uses structlog: every line is an event name plus named fields,
    # like  llm_call_done  tokens_in=812 tokens_out=64
    if log_format == LogFormat.JSON:
        renderer = structlog.processors.JSONRenderer()
    else:
        renderer = structlog.dev.ConsoleRenderer()

    structlog.configure(
        processors=[
            structlog.contextvars.merge_contextvars,      # fields bound for this request (Session 3)
            structlog.processors.add_log_level,           # level="info"
            structlog.processors.TimeStamper(fmt="iso"),  # timestamp="2026-12-06T18:30:00Z"
            renderer,                                     # how the line looks: console or JSON
        ],
        # Lines below the level we chose are dropped before any work is done
        wrapper_class=structlog.make_filtering_bound_logger(logging.getLevelNamesMapping()[level]),
        # Logs go to stderr, so they never mix with the answers the program prints
        logger_factory=structlog.PrintLoggerFactory(sys.stderr),
        cache_logger_on_first_use=True,
    )
