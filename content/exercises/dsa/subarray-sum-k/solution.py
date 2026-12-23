from collections import defaultdict


def subarray_sum(nums: list[int], k: int) -> int:
    check = defaultdict(int)
    total = 0
    count = 0
    check[0] = 1

    for num in nums:
        total += num
        diff = total - k

        if diff in check:
            count += check[diff]

        check[total] += 1

    return count
