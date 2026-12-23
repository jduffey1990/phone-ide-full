def longest_consecutive(nums: list[int]) -> int:
    best = 0
    final = set(nums)

    for num in final:
        if num - 1 not in final:
            length = 1
            while num + length in final:
                length += 1

            best = max(best, length)

    return best
