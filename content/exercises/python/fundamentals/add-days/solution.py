from datetime import date, timedelta


def add_days(s, n):
    return (date.fromisoformat(s) + timedelta(days=n)).isoformat()
