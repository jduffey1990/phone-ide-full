class _Namespace:
    """Gives the checks below `m.name` access to the learner's functions."""

    def __getattr__(self, name):
        return globals()[name]


m = _Namespace()


def grid_ok(m):
    g = m.grid(2, 3)
    g[0][0] = 1
    return g == [[1, 0, 0], [0, 0, 0]]


def test_grid():
    """grid"""
    assert grid_ok(m)


def test_concat():
    """concat"""
    assert concat([1], [2, 3]) == [1, 2, 3]


def test_contains():
    """contains"""
    assert contains([1, 2], 2) is True and contains([1, 2], 3) is False
