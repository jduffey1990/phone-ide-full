import statistics


def middle_value(arr):
    return statistics.median(arr)


def clamp(x, lo, hi):
    return max(lo, min(x, hi))


def in_range(x, lo, hi):
    return lo <= x <= hi
