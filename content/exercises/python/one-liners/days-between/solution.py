from datetime import date, datetime, timedelta, timezone


def days_between(start: date, end: date) -> int:
    return (end - start).days
