from datetime import date, datetime, timedelta, timezone


def test_parse_stamp():
    """Turn 'month/day/year hour:minute' text into a datetime: '03/10/2024 14:30' -> 10 March 202"""
    assert parse_stamp("03/10/2024 14:30") == datetime(2024, 3, 10, 14, 30)
    assert parse_stamp("12/01/2023 09:05") == datetime(2023, 12, 1, 9, 5)
