class _Namespace:
    """Gives the checks below `m.name` access to the learner's functions."""

    def __getattr__(self, name):
        return globals()[name]


m = _Namespace()


def deep_copy_ok(m):
    orig = [[1], [2]]
    cp = m.deep_copy(orig)
    cp[0].append(9)
    return orig == [[1], [2]] and cp == [[1, 9], [2]]

def pair_ok(m):
    Pair = m.pair_type()
    p = Pair(1, 2)
    l, r = p
    return p.left == 1 and p.right == 2 and (l, r) == (1, 2) and p == (1, 2)


def test_pair_type():
    """pair_type"""
    assert pair_ok(m)


def test_deep_copy():
    """deep_copy"""
    assert deep_copy_ok(m)
