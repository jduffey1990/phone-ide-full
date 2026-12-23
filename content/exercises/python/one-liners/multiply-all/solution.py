from functools import cache, cmp_to_key, partial, reduce


def multiply_all(nums: list[int]) -> int:
    return reduce(lambda a, b: a * b, nums, 1)
