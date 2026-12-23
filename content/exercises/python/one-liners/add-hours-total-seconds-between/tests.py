from datetime import date, datetime, timedelta, timezone


DT = datetime(2026, 10, 19, 18, 37, 8)


def test_add_hours():
    """add_hours"""
    assert add_hours(DT, 6) == datetime(2026, 10, 20, 0, 37, 8)


def test_total_seconds_between():
    """total_seconds_between"""
    assert total_seconds_between(DT, DT + timedelta(minutes=2)) == 120.0
