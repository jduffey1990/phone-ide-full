from datetime import date, datetime, timedelta, timezone


def test_due_date():
    """The date n days after start. n may be negative, and month and year ends must roll over."""
    assert due_date(date(2024, 2, 27), 3) == date(2024, 3, 1)
    assert due_date(date(2024, 12, 31), 1) == date(2025, 1, 1)
    assert due_date(date(2024, 3, 1), -1) == date(2024, 2, 29)
    assert due_date(date(2024, 3, 1), 0) == date(2024, 3, 1)
