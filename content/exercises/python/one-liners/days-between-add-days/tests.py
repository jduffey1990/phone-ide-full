from datetime import date, datetime, timedelta, timezone


def test_days_between():
    """days_between"""
    assert days_between(date(2026, 10, 1), date(2026, 10, 19)) == 18


def test_add_days():
    """add_days"""
    assert add_days(date(2026, 10, 30), 3) == date(2026, 11, 2)
