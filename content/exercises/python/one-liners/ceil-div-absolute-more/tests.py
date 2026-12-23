def test_ceil_div():
    """ceil_div"""
    assert ceil_div(7, 2) == 4 and ceil_div(6, 2) == 3


def test_absolute():
    """absolute"""
    assert absolute(-3) == 3


def test_infinity():
    """infinity"""
    assert infinity() > 10 ** 100
