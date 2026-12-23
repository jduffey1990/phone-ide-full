from datetime import date, datetime, timedelta, timezone


DT = datetime(2026, 10, 19, 18, 37, 8)


def test_format_ymd():
    """format_ymd"""
    assert format_ymd(DT) == "2026-10-19"


def test_weekday_name():
    """weekday_name"""
    assert weekday_name(DT) == "Monday"


def test_weekday_number():
    """weekday_number"""
    assert weekday_number(DT) == 0
