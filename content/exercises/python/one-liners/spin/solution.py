from collections import Counter, defaultdict, deque, namedtuple


def spin(ring: deque, k: int) -> None:
    ring.rotate(k)
