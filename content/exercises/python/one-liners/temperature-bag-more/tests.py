class _Namespace:
    """Gives the checks below `m.name` access to the learner's functions."""

    def __getattr__(self, name):
        return globals()[name]


m = _Namespace()


def temperature_ok(m):
    t = m.Temperature(20)
    return t.c == 20 and repr(t) == "Temperature(c=20)"

def vec_ok(m):
    V = m.Vec
    return V(1, 2) == V(1, 2) and not (V(1, 2) == V(2, 1)) and V(1, 2) + V(3, 4) == V(4, 6)


def test_Temperature():
    """Temperature"""
    assert temperature_ok(m)


def test_Bag():
    """Bag"""
    assert len(Bag([1, 2])) == 2


def test_Vec():
    """Vec"""
    assert vec_ok(m)
