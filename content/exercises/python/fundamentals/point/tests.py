class _Namespace:
    """Gives the checks below `m.name` access to the learner's functions."""

    def __getattr__(self, name):
        return globals()[name]


m = _Namespace()


def point_ok(m):
    P = m.Point
    return P(1, 2) == P(1, 2) and len({P(1, 2), P(1, 2)}) == 1 and repr(P(1, 2)) == "Point(x=1, y=2)" and P(1, 2).x == 1


def test_Point():
    """Point"""
    assert point_ok(m)
