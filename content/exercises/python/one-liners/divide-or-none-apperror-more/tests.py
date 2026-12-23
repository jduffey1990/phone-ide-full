class _Namespace:
    """Gives the checks below `m.name` access to the learner's functions."""

    def __getattr__(self, name):
        return globals()[name]


m = _Namespace()


def raises(exc, fn):
    try:
        fn()
    except exc:
        return True
    except Exception:
        return False
    return False

def app_error_ok(m):
    return issubclass(m.AppError, Exception) and raises(m.AppError, lambda: m.raise_app_error("x"))


def test_divide_or_none():
    """divide_or_none"""
    assert divide_or_none(1, 0) is None and divide_or_none(6, 3) == 2


def test_AppError___raise_app_error():
    """AppError / raise_app_error"""
    assert app_error_ok(m)


def test_validate_positive():
    """validate_positive"""
    assert validate_positive(3) == 3 and raises(ValueError, lambda: validate_positive(0))
