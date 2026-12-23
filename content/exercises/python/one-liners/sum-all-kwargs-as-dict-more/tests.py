class _Namespace:
    """Gives the checks below `m.name` access to the learner's functions."""

    def __getattr__(self, name):
        return globals()[name]


m = _Namespace()


def call_with_ok(m):
    def add(a, b):
        return a + b
    return m.call_with_list(add, [1, 2]) == 3 and m.call_with_dict(add, {"a": 1, "b": 2}) == 3


def test_sum_all():
    """sum_all"""
    assert sum_all(1, 2, 3) == 6 and sum_all() == 0


def test_kwargs_as_dict():
    """kwargs_as_dict"""
    assert kwargs_as_dict(a=1, b=2) == {"a": 1, "b": 2}


def test_call_with_list___call_with_dict():
    """call_with_list / call_with_dict"""
    assert call_with_ok(m)
