def test_offer():
    """Add item to the min-heap, then remove and return the smallest (which may be item itself). """
    args = [[2, 5, 7], 6]
    assert offer(*args) == 2
    assert args[0] == [5, 6, 7]
    args = [[2, 5, 7], 1]
    assert offer(*args) == 1
    assert args[0] == [2, 5, 7]
    args = [[], 3]
    assert offer(*args) == 3
    assert args[0] == []
