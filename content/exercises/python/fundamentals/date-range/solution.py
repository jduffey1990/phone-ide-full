from datetime import date, timedelta


def date_range(start, end):
    cur = date.fromisoformat(start)
    stop = date.fromisoformat(end)
    out = []
    while cur <= stop:
        out.append(cur.isoformat())
        cur += timedelta(days=1)
    return out
