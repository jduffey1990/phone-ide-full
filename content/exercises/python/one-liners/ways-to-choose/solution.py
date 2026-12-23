from math import ceil, comb, floor, gcd, inf, isclose, isqrt


def ways_to_choose(n: int, k: int) -> int:
    return comb(n, k)
