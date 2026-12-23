from datetime import date, datetime, timedelta, timezone


DT = datetime(2026, 10, 19, 18, 37, 8)


def test_make_date():
    """make_date"""
    assert make_date(2026, 10, 19) == date(2026, 10, 19)


def test_date_part():
    """date_part"""
    assert date_part(DT) == date(2026, 10, 19)


def test_year_month_day():
    """year_month_day"""
    assert year_month_day(DT) == (2026, 10, 19)
