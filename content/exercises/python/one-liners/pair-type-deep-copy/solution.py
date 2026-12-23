import copy
from collections import Counter, defaultdict, deque, namedtuple


def pair_type():
    return namedtuple("Pair", "left right")


def deep_copy(nested):
    return copy.deepcopy(nested)
