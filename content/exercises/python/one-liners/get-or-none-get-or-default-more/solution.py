def get_or_none(d, key):
    return d.get(key)


def get_or_default(d, key, default):
    return d.get(key, default)


def get_or_error(d, key):
    return d[key]
