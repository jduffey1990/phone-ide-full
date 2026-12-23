def mutates_returns_none(fn, obj, expected):
    return fn(obj) is None and obj == expected


def test_middle_item():
    """middle_item"""
    assert middle_item([1, 2, 3]) == 2 and middle_item([1, 2, 3, 4]) == 3


def test_replace_slice():
    """replace_slice"""
    assert mutates_returns_none(lambda a: replace_slice(a, 1, 3, [9, 9, 9]), [1, 2, 3, 4], [1, 9, 9, 9, 4])


def test_delete_slice():
    """delete_slice"""
    assert mutates_returns_none(lambda a: delete_slice(a, 1, 3), [1, 2, 3, 4], [1, 4])
