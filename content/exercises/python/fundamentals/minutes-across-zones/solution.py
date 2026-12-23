from datetime import datetime


def minutes_between(start: str, end: str) -> int:
    a = datetime.fromisoformat(start)
    b = datetime.fromisoformat(end)
    return int((b - a).total_seconds() // 60)
