from datetime import date, datetime, timedelta, timezone


def iso_to_datetime(s):
    return datetime.fromisoformat(s)


def datetime_to_iso(dt):
    return dt.isoformat()


def parse_us_date(s):
    return datetime.strptime(s, "%m/%d/%Y")
