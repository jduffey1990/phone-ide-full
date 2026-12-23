def test_list_from_range():
    """list_from_range"""
    assert list_from_range(2, 10, 3) == [2, 5, 8]


def test_countdown():
    """countdown"""
    assert countdown(5) == [5, 4, 3, 2, 1]


def test_reversed_copy():
    """reversed_copy"""
    assert reversed_copy([1, 2, 3]) == [3, 2, 1]
