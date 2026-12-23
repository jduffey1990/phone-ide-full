def test_all_positive():
    """all_positive"""
    assert all_positive([1, 2]) is True and all_positive([1, 0]) is False


def test_any_negative():
    """any_negative"""
    assert any_negative([1, -2]) is True and any_negative([1]) is False


def test_all_of_empty():
    """all_of_empty"""
    assert all_of_empty() is True
