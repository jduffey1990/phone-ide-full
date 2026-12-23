from datetime import date, datetime, timedelta, timezone


def add_hours(dt, n):
    return dt + timedelta(hours=n)


def total_seconds_between(a, b):
    return (b - a).total_seconds()
