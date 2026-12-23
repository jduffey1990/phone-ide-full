def test_is_sorted():
    """is_sorted"""
    assert is_sorted([1, 2, 2]) and not is_sorted([2, 1])
