import math


class _Namespace:
    """Gives the checks below `m.name` access to the learner's functions."""

    def __getattr__(self, name):
        return globals()[name]


m = _Namespace()


def circle_ok(m):
    return math.isclose(m.Circle(2).area, math.pi * 4)

def config_ok(m):
    c = m.Config.from_dict({"host": "x", "port": 1})
    return isinstance(c, m.Config) and c.host == "x" and c.port == 1


def test_Countdown():
    """Countdown"""
    assert list(Countdown(3)) == [3, 2, 1]


def test_Circle():
    """Circle"""
    assert circle_ok(m)


def test_Config():
    """Config"""
    assert config_ok(m)
