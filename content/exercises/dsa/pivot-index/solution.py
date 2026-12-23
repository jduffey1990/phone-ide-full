def pivot_index(nums: list[int]) -> int:
    total = sum(nums)
    seen = 0

    for idx, num in enumerate(nums):
        diff = total - num - seen
        if diff == seen:
            return idx

        seen += num
    return -1
