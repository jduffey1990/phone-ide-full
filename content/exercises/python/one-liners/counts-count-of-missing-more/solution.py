from collections import Counter, defaultdict, deque, namedtuple


def counts(arr):
    return Counter(arr)


def count_of_missing(c, key):
    return c[key]


def most_common_pairs(arr, k):
    return Counter(arr).most_common(k)
