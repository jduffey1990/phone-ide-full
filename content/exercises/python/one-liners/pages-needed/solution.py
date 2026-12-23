from math import ceil, comb, floor, gcd, inf, isclose, isqrt


def pages_needed(items: int, per_page: int) -> int:
    return ceil(items / per_page)
