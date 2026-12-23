def raises(exc, fn):
    try:
        fn()
    except exc:
        return True
    except Exception:
        return False
    return False


def test_NotFoundError___find_or_raise():
    """NotFoundError / find_or_raise"""
    assert issubclass(NotFoundError, Exception) and find_or_raise({"a": 1}, "a") == 1 and raises(NotFoundError, lambda: find_or_raise({}, "z"))
