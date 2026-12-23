def has_negative(nums: list[int]) -> bool:
    return any(n<0 for n in nums)
