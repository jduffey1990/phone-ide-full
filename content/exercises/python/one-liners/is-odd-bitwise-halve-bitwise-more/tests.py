def test_is_odd_bitwise():
    """is_odd_bitwise"""
    assert is_odd_bitwise(3) is True and is_odd_bitwise(4) is False


def test_halve_bitwise():
    """halve_bitwise"""
    assert halve_bitwise(10) == 5


def test_double_bitwise():
    """double_bitwise"""
    assert double_bitwise(5) == 10
