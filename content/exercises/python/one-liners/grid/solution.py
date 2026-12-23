from itertools import accumulate, chain, combinations, groupby, islice, pairwise, permutations, product, zip_longest


def grid(rows: int, cols: int) -> list[tuple[int, int]]:
    return list(product(range(rows), range(cols)))
