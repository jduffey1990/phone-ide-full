from datetime import date, datetime, timedelta, timezone


def days_between(a, b):
    return (b - a).days


def add_days(dt, n):
    return dt + timedelta(days=n)
