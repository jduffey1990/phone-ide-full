from collections import Counter, defaultdict, deque


def common_with_counts(a, b):
    return sorted((Counter(a) & Counter(b)).elements())
