import functools
import time


def retry(times: int, delay: float = 0):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            for attempt in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    if delay and attempt < times - 1:
                        time.sleep(delay)
            raise last_exception
        return wrapper
    return decorator
