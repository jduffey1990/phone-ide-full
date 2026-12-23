from itertools import accumulate, chain, combinations, groupby, islice, pairwise, permutations, product, zip_longest


def flatten(rows: list[list]) -> list:
    return list(chain.from_iterable(rows))
