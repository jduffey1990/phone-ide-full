from collections import Counter, defaultdict, deque, namedtuple


def last_n(items: list, n: int) -> list:
    return list(deque(items, maxlen=n))
