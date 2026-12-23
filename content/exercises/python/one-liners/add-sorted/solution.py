from bisect import bisect_left, bisect_right, insort


def add_sorted(nums: list[int], x: int) -> None:
    insort(nums, x)
