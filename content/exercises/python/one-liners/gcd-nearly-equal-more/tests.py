def test_gcd():
    """gcd"""
    assert gcd(12, 18) == 6


def test_nearly_equal():
    """nearly_equal"""
    assert nearly_equal(0.1 + 0.2, 0.3) is True


def test_average():
    """average"""
    assert average([1, 2, 3]) == 2
