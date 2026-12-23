from functools import cache, cmp_to_key, partial, reduce


def fib(n: int) -> int:
    @cache
    def go(k: int) -> int:
        return k if k < 2 else go(k - 1) + go(k - 2)
    return go(n)
