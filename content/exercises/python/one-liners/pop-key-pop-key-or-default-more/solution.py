def pop_key(d, key):
    return d.pop(key)


def pop_key_or_default(d, key, default):
    return d.pop(key, default)


def pop_last_inserted(d):
    return d.popitem()
