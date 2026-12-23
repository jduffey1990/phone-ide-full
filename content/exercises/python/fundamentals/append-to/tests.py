class _Namespace:
    """Gives the checks below `m.name` access to the learner's functions."""

    def __getattr__(self, name):
        return globals()[name]


m = _Namespace()


def append_to_ok(m):
    return m.append_to(1) == [1] and m.append_to(2) == [2] and m.append_to(3, [0]) == [0, 3]


def test_append_to():
    """append_to"""
    assert append_to_ok(m)
