class _Namespace:
    """Gives the checks below `m.name` access to the learner's functions."""

    def __getattr__(self, name):
        return globals()[name]


m = _Namespace()


def mutates_returns_none(fn, obj, expected):
    return fn(obj) is None and obj == expected

def set_if_missing_ok(m):
    d = {"a": 1}
    return m.set_if_missing(d, "a", 9) == 1 and m.set_if_missing(d, "b", 9) == 9 and d == {"a": 1, "b": 9}

def setdefault_append_ok(m):
    d = {}
    m.setdefault_append(d, "k", 1)
    m.setdefault_append(d, "k", 2)
    return d == {"k": [1, 2]}


def test_set_if_missing():
    """set_if_missing"""
    assert set_if_missing_ok(m)


def test_setdefault_append():
    """setdefault_append"""
    assert setdefault_append_ok(m)


def test_update_with():
    """update_with"""
    assert mutates_returns_none(lambda d: update_with(d, {"b": 2}), {"a": 1}, {"a": 1, "b": 2})
