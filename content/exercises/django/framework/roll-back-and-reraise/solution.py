from contextlib import contextmanager


@contextmanager
def atomic(store):
    snapshot = dict(store)
    try:
        yield
    except BaseException:
        store.clear()
        store.update(snapshot)
        raise
