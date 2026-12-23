class NotFoundError(Exception):
    pass


def find_or_raise(d, key):
    if key not in d:
        raise NotFoundError(key)
    return d[key]
