def test_is_subset():
    """is_subset"""
    assert is_subset({1}, {1, 2}) is True and is_subset({3}, {1}) is False


def test_is_disjoint():
    """is_disjoint"""
    assert is_disjoint({1}, {2}) is True and is_disjoint({1}, {1}) is False


def test_unique_count():
    """unique_count"""
    assert unique_count([1, 1, 2]) == 2
