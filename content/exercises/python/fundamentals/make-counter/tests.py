class _Namespace:
    """Gives the checks below `m.name` access to the learner's functions."""

    def __getattr__(self, name):
        return globals()[name]


m = _Namespace()


def counter_ok(m):
    c = m.make_counter()
    return [c(), c(), c()] == [1, 2, 3] and m.make_counter()() == 1


def test_make_counter():
    """make_counter"""
    assert counter_ok(m)
