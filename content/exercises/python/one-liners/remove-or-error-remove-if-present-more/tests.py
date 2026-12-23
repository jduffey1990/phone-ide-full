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


def test_remove_or_error():
    """remove_or_error"""
    assert mutates_returns_none(lambda s: remove_or_error(s, 1), {1, 2}, {2}) and raises(KeyError, lambda: remove_or_error(set(), 9))


def test_remove_if_present():
    """remove_if_present"""
    assert mutates_returns_none(lambda s: remove_if_present(s, 9), {1}, {1}) and mutates_returns_none(lambda s: remove_if_present(s, 1), {1, 2}, {2})


def test_union():
    """union"""
    assert union({1}, {2}) == {1, 2}
