class _Namespace:
    """Gives the checks below `m.name` access to the learner's functions."""

    def __getattr__(self, name):
        return globals()[name]


m = _Namespace()


def random_int_ok(m):
    vals = {m.random_int(1, 3) for _ in range(200)}
    return vals == {1, 2, 3}


def test_random_int():
    """random_int"""
    assert random_int_ok(m)


def test_random_item():
    """random_item"""
    assert all(random_item([1, 2]) in (1, 2) for _ in range(20))
