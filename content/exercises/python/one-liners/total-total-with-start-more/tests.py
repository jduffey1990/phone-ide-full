def test_total():
    """total"""
    assert total([1, 2, 3]) == 6


def test_total_with_start():
    """total_with_start"""
    assert total_with_start([1, 2], 10) == 13


def test_smallest():
    """smallest"""
    assert smallest([3, 1, 2]) == 1
