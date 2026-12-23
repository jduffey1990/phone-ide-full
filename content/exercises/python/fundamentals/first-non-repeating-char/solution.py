from collections import Counter, defaultdict, deque


def first_non_repeating_char(s):
    counts = Counter(s)
    return next((c for c in s if counts[c] == 1), None)
