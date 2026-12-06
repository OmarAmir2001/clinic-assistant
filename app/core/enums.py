from enum import StrEnum


class LogFormat(StrEnum):
    """How each log line looks."""
    CONSOLE = "console"  # coloured and easy to read, for development
    JSON = "json"        # one JSON object per line, for log tools in production


class LogLevel(StrEnum):
    """How much the app writes to its log."""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"


class Role(StrEnum):
    """Who is speaking in a conversation with the model."""
    SYSTEM = "system"
    USER = "user"
    ASSISTANT = "assistant"
