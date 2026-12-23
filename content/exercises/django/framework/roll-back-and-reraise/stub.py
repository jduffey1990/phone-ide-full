from contextlib import contextmanager


@contextmanager
def atomic(store):
    yield
