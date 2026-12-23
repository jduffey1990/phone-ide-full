from datetime import date, datetime, timedelta, timezone


def parse_day(text: str) -> date:
    return date.fromisoformat(text)
