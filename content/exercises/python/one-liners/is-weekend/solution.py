from datetime import date, datetime, timedelta, timezone


def is_weekend(d: date) -> bool:
    return d.weekday() >= 5
