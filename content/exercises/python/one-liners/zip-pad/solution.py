from itertools import accumulate, chain, combinations, groupby, islice, pairwise, permutations, product, zip_longest


def zip_pad(a: list, b: list, fill: object) -> list[tuple]:
    return list(zip_longest(a, b, fillvalue=fill))
