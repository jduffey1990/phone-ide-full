def product_except_self(nums: list[int]) -> list[int]:
    final = [1] * len(nums)

    left = 1
    for idx in range(len(nums)):
        final[idx] = left * final[idx]
        left = left * nums[idx]

    right = 1
    for idx in reversed(range(len(nums))):
        final[idx] = right * final[idx]
        right = right * nums[idx]

    return final
