from itertools import accumulate, chain, combinations, groupby, islice, pairwise, permutations, product, zip_longest


def pairs(items: list) -> list[tuple]:
    return list(combinations(items, 2))
