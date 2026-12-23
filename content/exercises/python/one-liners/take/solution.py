from collections.abc import Iterator


from itertools import accumulate, chain, combinations, groupby, islice, pairwise, permutations, product, zip_longest


def take(stream: Iterator, n: int) -> list:
    return list(islice(stream, n))
