def mutates_returns_none(fn, obj, expected):
    return fn(obj) is None and obj == expected


def test_insert_sorted():
    """insert_sorted"""
    assert mutates_returns_none(lambda a: insert_sorted(a, 3), [1, 2, 4], [1, 2, 3, 4])


def test_leftmost_insert_point():
    """leftmost_insert_point"""
    assert leftmost_insert_point([1, 3, 3, 5], 3) == 1


def test_rightmost_insert_point():
    """rightmost_insert_point"""
    assert rightmost_insert_point([1, 3, 3, 5], 3) == 3
