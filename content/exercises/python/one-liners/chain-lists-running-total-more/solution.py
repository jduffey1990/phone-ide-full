from itertools import accumulate, chain, combinations, count, islice, pairwise, permutations, product, zip_longest


def chain_lists(lists):
    return list(chain.from_iterable(lists))


def running_total(arr):
    return list(accumulate(arr))


def consecutive_pairs(arr):
    return list(pairwise(arr))
