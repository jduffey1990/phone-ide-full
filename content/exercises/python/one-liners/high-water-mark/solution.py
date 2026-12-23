from itertools import accumulate


def high_water(levels: list) -> list:
    return list(accumulate(levels, max))
