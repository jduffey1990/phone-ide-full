def test_window_in_the_middle():
    """The best window sits in the middle"""
    assert max_subarray_k([2, 1, 5, 1, 3, 2], 3) == 9


def test_pairs():
    """A window of two"""
    assert max_subarray_k([2, 3, 4, 1, 5], 2) == 7


def test_wider_window():
    """A window of four"""
    assert max_subarray_k([1, 4, 2, 10, 23, 3, 1, 0, 20], 4) == 39


def test_first_window():
    """The best window is the first one"""
    assert max_subarray_k([9, 8, 1, 1], 2) == 17


def test_last_window():
    """The best window is the last one"""
    assert max_subarray_k([1, 1, 1, 5, 6], 2) == 11


def test_all_negative():
    """All negative: the best starts from the first window, not from 0"""
    assert max_subarray_k([-1, -2, -3, -4], 2) == -3


def test_window_of_one():
    """A window of one is the largest element"""
    assert max_subarray_k([1, 3, 2], 1) == 3


def test_whole_list():
    """k equal to the length sums the whole list"""
    assert max_subarray_k([1, 2, 3], 3) == 6


def test_long_list():
    """100,000 numbers with a window of 50,000"""
    assert max_subarray_k([1] * 100000, 50000) == 50000
