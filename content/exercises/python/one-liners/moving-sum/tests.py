def test_pairs():
    """Windows of two"""
    assert window_sums([1, 2, 3, 4], 2) == [3, 5, 7]


def test_no_partial_windows():
    """No short window at the end"""
    assert window_sums([5, 5, 5], 2) == [10, 10]


def test_whole_list():
    """k equal to the length gives one window"""
    assert window_sums([1, 2, 3], 3) == [6]


def test_k_too_big():
    """k longer than the list gives no windows"""
    assert window_sums([1, 2], 3) == []
