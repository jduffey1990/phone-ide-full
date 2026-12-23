from itertools import accumulate, chain, combinations, count, islice, pairwise, permutations, product, zip_longest


def zip_with_fill(a, b, fill):
    return list(zip_longest(a, b, fillvalue=fill))


def take(iterable, n):
    return list(islice(iterable, n))
