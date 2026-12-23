def first_or_default(iterable, default):
    return next(iter(iterable), default)


def chain_two(a, b):
    yield from a
    yield from b
