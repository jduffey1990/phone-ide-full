from itertools import accumulate, chain, combinations, groupby, islice, pairwise, permutations, product, zip_longest


def neighbors(nums: list[int]) -> list[tuple[int, int]]:
    return list(pairwise(nums))
