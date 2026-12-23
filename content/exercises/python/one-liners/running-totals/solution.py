from itertools import accumulate, chain, combinations, groupby, islice, pairwise, permutations, product, zip_longest


def running_totals(nums: list[int]) -> list[int]:
    return list(accumulate(nums))
