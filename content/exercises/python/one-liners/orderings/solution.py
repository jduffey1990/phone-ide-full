from itertools import accumulate, chain, combinations, groupby, islice, pairwise, permutations, product, zip_longest


def orderings(items: list) -> list[tuple]:
    return list(permutations(items))
