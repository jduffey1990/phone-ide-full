from collections.abc import Callable


from functools import cache, cmp_to_key, partial, reduce


def binary_parser() -> Callable[[str], int]:
    return partial(int, base=2)
