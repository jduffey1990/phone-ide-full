def max_subarray(nums: list[int]) -> int:
    best = curr = nums[0]
    for num in nums[1:]:
        curr = max(num, curr + num)
        best = max(best, curr)

    return best
