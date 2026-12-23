def test_to_int():
    """to_int"""
    assert to_int("42") == 42


def test_to_float():
    """to_float"""
    assert to_float("3.5") == 3.5


def test_truncate():
    """truncate"""
    assert truncate(3.9) == 3 and truncate(-3.9) == -3
