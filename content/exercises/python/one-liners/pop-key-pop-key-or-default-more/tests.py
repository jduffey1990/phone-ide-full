class _Namespace:
    """Gives the checks below `m.name` access to the learner's functions."""

    def __getattr__(self, name):
        return globals()[name]


m = _Namespace()


def pop_last_inserted_ok(m):
    d = {"a": 1, "b": 2}
    return m.pop_last_inserted(d) == ("b", 2) and d == {"a": 1}


def test_pop_key():
    """pop_key"""
    assert (lambda d: pop_key(d, "a") == 1 and d == {})({"a": 1})


def test_pop_key_or_default():
    """pop_key_or_default"""
    assert pop_key_or_default({}, "z", 0) == 0


def test_pop_last_inserted():
    """pop_last_inserted"""
    assert pop_last_inserted_ok(m)
