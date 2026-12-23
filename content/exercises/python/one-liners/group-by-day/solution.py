from itertools import groupby


def by_day(events: list) -> dict:
    return {day: [name for _, name in group] for day, group in groupby(sorted(events, key=lambda e: e[0]), key=lambda e: e[0])}
