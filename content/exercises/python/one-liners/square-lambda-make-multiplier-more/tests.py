class _Namespace:
    """Gives the checks below `m.name` access to the learner's functions."""

    def __getattr__(self, name):
        return globals()[name]


m = _Namespace()


def square_lambda_ok(m):
    f = m.square_lambda()
    return callable(f) and f(3) == 9


def test_square_lambda():
    """square_lambda"""
    assert square_lambda_ok(m)


def test_make_multiplier():
    """make_multiplier"""
    assert make_multiplier(3)(4) == 12


def test_compose():
    """compose"""
    assert compose(lambda x: x + 1, lambda x: x * 2)(5) == 11
