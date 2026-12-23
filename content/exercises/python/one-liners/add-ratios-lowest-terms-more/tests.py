from fractions import Fraction


def test_add_ratios():
    """n1/d1 + n2/d2 as one exact rational number in lowest terms: 1/3 + 1/6 -> exactly 1/2."""
    assert add_ratios(1, 3, 1, 6) == Fraction(1, 2)
    assert add_ratios(1, 3, 1, 3) == Fraction(2, 3)
    assert add_ratios(1, 10, 2, 10) == Fraction(3, 10)


def test_lowest_terms():
    """n/d reduced, as a (top, bottom) pair with the sign on top: (6, 8) -> (3, 4), (3, -6) -> (-"""
    assert lowest_terms(6, 8) == (3, 4)
    assert lowest_terms(3, -6) == (-1, 2)
    assert lowest_terms(0, 5) == (0, 1)
    assert lowest_terms(7, 1) == (7, 1)


def test_parse_ratio():
    """Turn text into an exact rational number: '6/8' -> 3/4, '0.75' -> 3/4, '1/3' -> 1/3. No spl"""
    assert parse_ratio("6/8") == Fraction(3, 4)
    assert parse_ratio("0.75") == Fraction(3, 4)
    assert parse_ratio("1/3") == Fraction(1, 3)
    assert parse_ratio("-2") == Fraction(-2)
