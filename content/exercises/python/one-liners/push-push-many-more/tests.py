def mutates_returns_none(fn, obj, expected):
    return fn(obj) is None and obj == expected


def test_push():
    """push"""
    assert mutates_returns_none(lambda a: push(a, 3), [1, 2], [1, 2, 3])


def test_push_many():
    """push_many"""
    assert mutates_returns_none(lambda a: push_many(a, [3, 4]), [1, 2], [1, 2, 3, 4])


def test_insert_at():
    """insert_at"""
    assert mutates_returns_none(lambda a: insert_at(a, 1, 9), [1, 2], [1, 9, 2])
