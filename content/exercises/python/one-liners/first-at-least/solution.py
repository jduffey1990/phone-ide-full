from bisect import bisect_left, bisect_right, insort


def first_at_least(nums: list[int], x: int) -> int:
    return bisect_left(nums, x)
