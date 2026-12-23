from datetime import date, datetime, timedelta, timezone


def month_start(d: date) -> date:
    return d.replace(day=1)
