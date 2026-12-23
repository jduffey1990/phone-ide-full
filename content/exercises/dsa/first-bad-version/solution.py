from collections.abc import Callable


def first_bad_version(n: int, is_bad: Callable[[int], bool]) -> int:
    left, right = 1, n
    while left < right:
        middle = (left + right) // 2
        if is_bad(middle):
            right = middle
        else:
            left = middle + 1
    return left
