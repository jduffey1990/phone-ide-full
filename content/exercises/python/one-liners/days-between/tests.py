from datetime import date, datetime, timedelta, timezone


def test_days_between():
    """Whole days from start to end. Negative when end comes first."""
    assert days_between(date(2024, 2, 28), date(2024, 3, 1)) == 2
    assert days_between(date(2023, 2, 28), date(2023, 3, 1)) == 1
    assert days_between(date(2024, 3, 1), date(2024, 2, 28)) == -2
    assert days_between(date(2024, 3, 1), date(2024, 3, 1)) == 0
