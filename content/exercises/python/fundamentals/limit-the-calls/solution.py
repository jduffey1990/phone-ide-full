import functools


def rate_limit(max_calls: int):
    def decorator(func):
        call_count = [0]

        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            if call_count[0] >= max_calls:
                raise RuntimeError(
                    f"Rate limit exceeded: {func.__name__} can only be called {max_calls} times"
                )
            call_count[0] += 1
            return func(*args, **kwargs)
        return wrapper
    return decorator
