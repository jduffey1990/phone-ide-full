def test_peaks_hold():
    """A peak holds until a higher one"""
    assert high_water([3, 5, 4, 7, 2]) == [3, 5, 5, 7, 7]


def test_falling():
    """Falling levels keep the first reading"""
    assert high_water([9, 4, 1]) == [9, 9, 9]


def test_negative():
    """Works below zero"""
    assert high_water([-5, -7, -1]) == [-5, -5, -1]


def test_empty():
    """No readings"""
    assert high_water([]) == []
