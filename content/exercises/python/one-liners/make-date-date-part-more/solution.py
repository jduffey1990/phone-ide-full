from datetime import date, datetime, timedelta, timezone


def make_date(y, m, d):
    return date(y, m, d)


def date_part(dt):
    return dt.date()


def year_month_day(dt):
    return dt.year, dt.month, dt.day
