class _Namespace:
    """Gives the checks below `m.name` access to the learner's functions."""

    def __getattr__(self, name):
        return globals()[name]


m = _Namespace()


def infinite_counter_ok(m):
    it = m.infinite_counter(5)
    return [next(it), next(it), next(it)] == [5, 6, 7]


def test_infinite_counter():
    """infinite_counter"""
    assert infinite_counter_ok(m)


def test_product_of():
    """product_of"""
    assert product_of([2, 3, 4]) == 24
