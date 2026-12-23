from datetime import date, datetime, timedelta, timezone


def test_month_start():
    """The first day of d's month, made from d itself rather than built from its parts."""
    assert month_start(date(2024, 3, 10)) == date(2024, 3, 1)
    assert month_start(date(2024, 2, 29)) == date(2024, 2, 1)
    assert month_start(date(2025, 1, 1)) == date(2025, 1, 1)
