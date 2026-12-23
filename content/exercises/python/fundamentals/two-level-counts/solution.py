from collections import Counter, defaultdict, deque


def two_level_counts(pairs):
    d = defaultdict(lambda: defaultdict(int))
    for a, b in pairs:
        d[a][b] += 1
    return d
