from collections import Counter, defaultdict, deque, namedtuple


def counter_sum(a, b):
    return Counter(a) + Counter(b)


def counter_min(a, b):
    return Counter(a) & Counter(b)


def expand_counter(c):
    return sorted(c.elements())
