def starts_with(s, prefix):
    return s.startswith(prefix)


def starts_with_any(s, prefixes):
    return s.startswith(tuple(prefixes))


def ends_with(s, suffix):
    return s.endswith(suffix)
