class _Namespace:
    """Gives the checks below `m.name` access to the learner's functions."""

    def __getattr__(self, name):
        return globals()[name]


m = _Namespace()


def shuffle_ok(m):
    a = list(range(20))
    r = m.shuffle_in_place(a)
    return r is None and sorted(a) == list(range(20)) and a != list(range(20))


def test_shuffle_in_place():
    """shuffle_in_place"""
    assert shuffle_ok(m)


def test_random_sample():
    """random_sample"""
    assert (lambda s: len(s) == 3 and len(set(s)) == 3 and set(s) <= set(range(10)))(random_sample(list(range(10)), 3))
