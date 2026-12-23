def set_if_missing(d, key, default):
    return d.setdefault(key, default)


def setdefault_append(d, key, val):
    d.setdefault(key, []).append(val)


def update_with(d, other):
    d.update(other)
