def is_subset(a, b):
    return a <= b


def is_disjoint(a, b):
    return a.isdisjoint(b)


def unique_count(arr):
    return len(set(arr))
