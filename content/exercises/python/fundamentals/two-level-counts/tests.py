class _Namespace:
    """Gives the checks below `m.name` access to the learner's functions."""

    def __getattr__(self, name):
        return globals()[name]


m = _Namespace()


def two_level_ok(m):
    d = m.two_level_counts([("a", "x"), ("a", "x"), ("a", "y")])
    return d["a"]["x"] == 2 and d["a"]["y"] == 1 and set(d) == {"a"}


def test_two_level_counts():
    """two_level_counts"""
    assert two_level_ok(m)
