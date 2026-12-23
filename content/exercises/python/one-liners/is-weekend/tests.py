from datetime import date, datetime, timedelta, timezone


def test_is_weekend():
    """True if d falls on a Saturday or a Sunday."""
    assert is_weekend(date(2024, 3, 9)) == True
    assert is_weekend(date(2024, 3, 10)) == True
    assert is_weekend(date(2024, 3, 8)) == False
    assert is_weekend(date(2024, 3, 11)) == False
