from datetime import date, datetime, timedelta, timezone


def due_date(start: date, n: int) -> date:
    return start + timedelta(days=n)
