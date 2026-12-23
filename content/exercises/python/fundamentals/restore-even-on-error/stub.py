from contextlib import contextmanager


@contextmanager
def overridden(settings: dict, key: str, value):
    old = settings[key]
    settings[key] = value
    yield
    settings[key] = old
