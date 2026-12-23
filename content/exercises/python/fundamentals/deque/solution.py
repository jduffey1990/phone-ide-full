from collections import deque


def last_n(items, n):
    return list(deque(items, maxlen=n))
