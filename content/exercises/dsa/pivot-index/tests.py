def test_pivot_in_the_middle():
    """The pivot sits in the middle"""
    assert pivot_index([1, 7, 3, 6, 5, 6]) == 3


def test_no_pivot():
    """No index balances"""
    assert pivot_index([1, 2, 3]) == -1


def test_first_index():
    """The first index works when everything after it sums to 0"""
    assert pivot_index([2, 1, -1]) == 0


def test_last_index():
    """The last index works when everything before it sums to 0"""
    assert pivot_index([1, -1, 2]) == 2


def test_own_value_is_on_neither_side():
    """The element at the pivot is on neither side"""
    assert pivot_index([2, 5, 2]) == 1


def test_leftmost():
    """When several indices balance, the leftmost wins"""
    assert pivot_index([0, 0, 0]) == 0


def test_single_element():
    """A single element has two empty sides"""
    assert pivot_index([5]) == 0


def test_empty():
    """An empty list has no pivot"""
    assert pivot_index([]) == -1


def test_long_list():
    """100,001 ones balance at the middle"""
    assert pivot_index([1] * 100001) == 50000
