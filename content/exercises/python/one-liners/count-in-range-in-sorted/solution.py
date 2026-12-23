from bisect import bisect_left, bisect_right, insort


def count_in_range(nums: list[int], lo: int, hi: int) -> int:
    return bisect_right(nums, hi) - bisect_left(nums, lo)


from bisect import bisect_left, bisect_right, insort


def in_sorted(nums: list[int], x: int) -> bool:
    i = bisect_left(nums, x)
    return i < len(nums) and nums[i] == x
