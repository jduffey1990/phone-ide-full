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


def test_has_key():
    """has_key"""
    assert has_key({"a": 1}, "a") is True and has_key({"a": 1}, 1) is False


def test_set_key():
    """set_key"""
    assert mutates_returns_none(lambda d: set_key(d, "b", 2), {"a": 1}, {"a": 1, "b": 2})


def test_delete_key():
    """delete_key"""
    assert mutates_returns_none(lambda d: delete_key(d, "a"), {"a": 1, "b": 2}, {"b": 2}) and raises(KeyError, lambda: delete_key({}, "z"))
