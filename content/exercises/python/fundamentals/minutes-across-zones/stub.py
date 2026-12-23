from datetime import datetime


def minutes_between(start: str, end: str) -> int:
    a = datetime.fromisoformat(start[:19])
    b = datetime.fromisoformat(end[:19])
    return int((b - a).total_seconds() // 60)
