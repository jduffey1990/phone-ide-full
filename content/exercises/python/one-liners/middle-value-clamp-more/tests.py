def test_middle_value():
    """middle_value"""
    assert middle_value([3, 1, 2]) == 2 and middle_value([1, 2, 3, 4]) == 2.5


def test_clamp():
    """clamp"""
    assert clamp(15, 0, 10) == 10 and clamp(-1, 0, 10) == 0 and clamp(5, 0, 10) == 5


def test_in_range():
    """in_range"""
    assert in_range(5, 1, 5) is True and in_range(6, 1, 5) is False
