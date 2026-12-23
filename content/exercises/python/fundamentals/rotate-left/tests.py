def test_rotate_left():
    """rotate_left"""
    assert rotate_left([1, 2, 3, 4], 1) == [2, 3, 4, 1] and rotate_left([1, 2, 3], 4) == [2, 3, 1]
