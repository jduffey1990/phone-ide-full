def raises(exc, fn):
    try:
        fn()
    except exc:
        return True
    except Exception:
        return False
    return False

def mutates_returns_none(fn, obj, expected):
    return fn(obj) is None and obj == expected


def test_remove_first_occurrence():
    """remove_first_occurrence"""
    assert mutates_returns_none(lambda a: remove_first_occurrence(a, 1), [1, 2, 1], [2, 1])


def test_delete_at():
    """delete_at"""
    assert mutates_returns_none(lambda a: delete_at(a, 1), [1, 2, 3], [1, 3])


def test_position_of():
    """position_of"""
    assert position_of([5, 6, 7], 6) == 1 and raises(ValueError, lambda: position_of([5], 9))
