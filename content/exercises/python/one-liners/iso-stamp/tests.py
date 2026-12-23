from datetime import date, datetime, timedelta, timezone


def test_iso_stamp():
    """The standard machine-readable text, with a 'T' between the day and the time: '2024-03-10T1"""
    assert iso_stamp(datetime(2024, 3, 10, 14, 30)) == "2024-03-10T14:30:00"
    assert iso_stamp(datetime(2024, 3, 5, 9, 5, 7)) == "2024-03-05T09:05:07"
