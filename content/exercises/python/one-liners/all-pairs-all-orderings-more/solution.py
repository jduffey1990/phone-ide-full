from itertools import accumulate, chain, combinations, count, islice, pairwise, permutations, product, zip_longest


def all_pairs(arr):
    return list(combinations(arr, 2))


def all_orderings(arr):
    return list(permutations(arr))


def cartesian(a, b):
    return list(product(a, b))
