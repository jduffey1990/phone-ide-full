def mutates_returns_none(fn, obj, expected):
    return fn(obj) is None and obj == expected


def test_empty_set():
    """empty_set"""
    assert empty_set() == set() and isinstance(empty_set(), set)


def test_add_item():
    """add_item"""
    assert mutates_returns_none(lambda s: add_item(s, 2), {1}, {1, 2})


def test_add_many():
    """add_many"""
    assert mutates_returns_none(lambda s: add_many(s, [2, 3]), {1}, {1, 2, 3})
