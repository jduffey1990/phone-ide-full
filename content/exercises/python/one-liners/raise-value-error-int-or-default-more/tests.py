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

def error_message_ok(m):
    def boom():
        raise ValueError("bad thing")
    return m.error_message(boom) == "bad thing" and m.error_message(lambda: None) is None


def test_raise_value_error():
    """raise_value_error"""
    assert raises(ValueError, lambda: raise_value_error("x"))


def test_int_or_default():
    """int_or_default"""
    assert int_or_default("12", 0) == 12 and int_or_default("x", 0) == 0


def test_error_message():
    """error_message"""
    assert error_message_ok(m)
