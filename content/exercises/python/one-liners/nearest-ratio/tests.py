from fractions import Fraction


def test_nearest_ratio():
    """The exact rational number closest to x whose bottom is at most max_bottom: (3.14159, 10) -"""
    assert nearest_ratio(3.14159, 10) == Fraction(22, 7)
    assert nearest_ratio(0.3333, 10) == Fraction(1, 3)
    assert nearest_ratio(0.1, 100) == Fraction(1, 10)
    assert nearest_ratio(0.5, 1) == Fraction(0)
