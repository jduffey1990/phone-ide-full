from collections import Counter, defaultdict, deque, namedtuple


def make_point(x: int, y: int) -> tuple:
    return namedtuple("Point", "x y")(x, y)
