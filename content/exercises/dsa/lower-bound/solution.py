from collections.abc import Callable


def lower_bound[T](items: list[T], target: T, compare: Callable[[T, T], int]) -> int:
    lo, hi = 0, len(items)
    while lo < hi:
        mid = (lo + hi) // 2
        if compare(items[mid], target) < 0:
            lo = mid + 1
        else:
            hi = mid
    return lo
