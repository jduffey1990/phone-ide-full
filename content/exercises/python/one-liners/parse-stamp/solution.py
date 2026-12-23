from datetime import date, datetime, timedelta, timezone


def parse_stamp(text: str) -> datetime:
    return datetime.strptime(text, "%m/%d/%Y %H:%M")
