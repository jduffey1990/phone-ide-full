from collections import Counter, defaultdict, deque, namedtuple


def int_default_dict():
    return defaultdict(int)


def list_default_dict():
    return defaultdict(list)


def counts_with_defaultdict(arr):
    d = defaultdict(int)
    for x in arr:
        d[x] += 1
    return d
