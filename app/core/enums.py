# app/core/enums.py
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


class Specialty(StrEnum):
    """The clinic's medical specialties."""
    DERMATOLOGY = "dermatology"
    PEDIATRICS = "pediatrics"
    INTERNAL_MEDICINE = "internal-medicine"
    DENTISTRY = "dentistry"


class Weekday(StrEnum):
    """Days of the week, starting from Saturday like the clinic's week."""
    SATURDAY = "saturday"
    SUNDAY = "sunday"
    MONDAY = "monday"
    TUESDAY = "tuesday"
    WEDNESDAY = "wednesday"
    THURSDAY = "thursday"
    FRIDAY = "friday"


class DocumentType(StrEnum):
    """The only kinds of file the clinic may upload (an allowlist)."""
    PDF = "pdf"
    TXT = "txt"
    MD = "md"


class AppointmentStatus(StrEnum):
    """Where a booking stands. A cancelled booking stays in the table, so its history is kept."""
    BOOKED = "booked"
    CANCELLED = "cancelled"
