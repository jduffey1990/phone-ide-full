from datetime import date, datetime, timedelta, timezone


def check(predicate):
    """Wrap a predicate so that a wrong type of answer counts as a failure instead of raising inside the checker."""
    def run(got):
        try:
            return bool(predicate(got))
        except Exception:
            return False
    return run


def utc_moment(expected):
    """Same instant as expected AND carrying a zero UTC offset (a local-time or naive datetime does not pass)."""
    return check(lambda got: got == expected and got.utcoffset() == timedelta(0))


def test_from_epoch():
    """The moment ts seconds after the Unix epoch, as a datetime that knows it is in UTC (not loc"""
    got = from_epoch(0)
    assert utc_moment(datetime(1970, 1, 1, tzinfo=timezone.utc))(got)
    got = from_epoch(1710081000)
    assert utc_moment(datetime(2024, 3, 10, 14, 30, tzinfo=timezone.utc))(got)
