def test_every_other():
    """every_other"""
    assert every_other([1, 2, 3, 4, 5]) == [1, 3, 5]


def test_every_other_from_second():
    """every_other_from_second"""
    assert every_other_from_second([1, 2, 3, 4, 5]) == [2, 4]


def test_window():
    """window"""
    assert window([1, 2, 3, 4, 5], 1, 3) == [2, 3, 4]
