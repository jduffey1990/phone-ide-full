from functools import reduce
from itertools import accumulate, chain, combinations, count, islice, pairwise, permutations, product, zip_longest


def infinite_counter(start):
    return count(start)


def product_of(arr):
    return reduce(lambda a, b: a * b, arr, 1)
