from datetime import date, datetime, timedelta, timezone


DT = datetime(2026, 10, 19, 18, 37, 8)


def test_iso_to_datetime():
    """iso_to_datetime"""
    assert iso_to_datetime("2026-10-14T18:37:08Z").hour == 18


def test_datetime_to_iso():
    """datetime_to_iso"""
    assert datetime_to_iso(DT) == "2026-10-19T18:37:08"


def test_parse_us_date():
    """parse_us_date"""
    assert parse_us_date("10/19/2026") == datetime(2026, 10, 19)
