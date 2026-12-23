def raises(exc, fn):
    try:
        fn()
    except exc:
        return True
    except Exception:
        return False
    return False


def test_get_or_none():
    """get_or_none"""
    assert get_or_none({"a": 1}, "a") == 1 and get_or_none({"a": 1}, "z") is None


def test_get_or_default():
    """get_or_default"""
    assert get_or_default({"a": 1}, "z", 0) == 0


def test_get_or_error():
    """get_or_error"""
    assert get_or_error({"a": 1}, "a") == 1 and raises(KeyError, lambda: get_or_error({}, "z"))
