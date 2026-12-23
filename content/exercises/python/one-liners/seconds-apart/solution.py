from datetime import date, datetime, timedelta, timezone


def seconds_apart(earlier: datetime, later: datetime) -> float:
    return (later - earlier).total_seconds()
