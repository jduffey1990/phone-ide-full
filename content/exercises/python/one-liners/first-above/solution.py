from bisect import bisect_left, bisect_right, insort


def first_above(nums: list[int], x: int) -> int:
    return bisect_right(nums, x)
