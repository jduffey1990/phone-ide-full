from datetime import date, datetime, timedelta, timezone


def from_epoch(ts: int) -> datetime:
    return datetime.fromtimestamp(ts, tz=timezone.utc)
