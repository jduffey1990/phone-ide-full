from datetime import date, datetime, timedelta, timezone


def test_seconds_apart():
    """All the seconds from earlier to later, whole days included. Negative when later comes firs"""
    assert seconds_apart(datetime(2024, 3, 10, 12, 0), datetime(2024, 3, 10, 12, 1, 30)) == 90.0
    assert seconds_apart(datetime(2024, 3, 10, 12, 0), datetime(2024, 3, 12, 12, 0, 30)) == 172830.0
    assert seconds_apart(datetime(2024, 3, 10, 12, 0, 30), datetime(2024, 3, 10, 12, 0)) == -30.0
