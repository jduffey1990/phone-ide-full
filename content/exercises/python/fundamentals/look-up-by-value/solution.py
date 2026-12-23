from enum import Enum


class Status(Enum):
    OPEN = "open"
    CLOSED = "closed"
    ON_HOLD = "on_hold"


def parse_status(raw: str) -> Status:
    return Status(raw.strip().lower())
