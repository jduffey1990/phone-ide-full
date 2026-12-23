from datetime import date, datetime, timedelta, timezone


def test_parse_day():
    """Turn an ISO day string into a date object: '2024-03-10' -> the 10th of March 2024. No spli"""
    assert parse_day("2024-03-10") == date(2024, 3, 10)
    assert parse_day("1999-12-31") == date(1999, 12, 31)
