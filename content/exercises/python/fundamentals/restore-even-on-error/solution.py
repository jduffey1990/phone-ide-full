from contextlib import contextmanager


@contextmanager
def overridden(settings: dict, key: str, value):
    old = settings[key]
    settings[key] = value
    try:
        yield
    finally:
        settings[key] = old
