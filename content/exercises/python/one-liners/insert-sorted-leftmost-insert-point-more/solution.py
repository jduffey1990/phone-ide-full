import bisect


def insert_sorted(sorted_arr, x):
    bisect.insort(sorted_arr, x)


def leftmost_insert_point(sorted_arr, x):
    return bisect.bisect_left(sorted_arr, x)


def rightmost_insert_point(sorted_arr, x):
    return bisect.bisect_right(sorted_arr, x)
