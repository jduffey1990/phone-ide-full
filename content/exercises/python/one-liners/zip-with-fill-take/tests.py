def test_zip_with_fill():
    """zip_with_fill"""
    assert zip_with_fill([1, 2], [3], 0) == [(1, 3), (2, 0)]


def test_take():
    """take"""
    assert take(iter(int, 1), 0) == [] and take(__import__("itertools").count(), 3) == [0, 1, 2]
