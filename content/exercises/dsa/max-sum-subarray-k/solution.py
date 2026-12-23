def max_subarray_k(nums: list[int], k: int) -> int:
    summed = sum(nums[:k])
    best = summed
    right = k

    while right < len(nums):
        summed += nums[right]
        summed -= nums[right - k]
        best = max(best, summed)
        right += 1

    return best
