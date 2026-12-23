from datetime import date, datetime, timedelta, timezone


def long_form(d: date) -> str:
    return d.strftime("%B %d, %Y")
