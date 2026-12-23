from functools import lru_cache


@lru_cache(maxsize=None)
def memo_fib(n):
    return n if n < 2 else memo_fib(n - 1) + memo_fib(n - 2)
