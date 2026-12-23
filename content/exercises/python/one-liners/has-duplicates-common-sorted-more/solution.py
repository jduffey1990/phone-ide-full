def has_duplicates(arr):
    return len(arr) != len(set(arr))


def common_sorted(a, b):
    return sorted(set(a) & set(b))


def hashable_set(arr):
    return frozenset(arr)
