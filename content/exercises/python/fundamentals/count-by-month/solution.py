from collections import Counter
from datetime import datetime

FMT = "%Y-%m-%dT%H:%M:%SZ"


def count_by_month(timestamps, year):
    counts = Counter()
    for ts in timestamps:
        dt = datetime.strptime(ts, FMT)
        if dt.year == year:
            counts[dt.strftime("%Y-%m")] += 1
    return {k: counts[k] for k in sorted(counts)}
