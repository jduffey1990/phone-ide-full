def test_modulo():
    """modulo"""
    assert modulo(-7, 3) == 2


def test_power():
    """power"""
    assert power(2, 10) == 1024


def test_power_mod():
    """power_mod"""
    assert power_mod(2, 10, 1000) == 24
