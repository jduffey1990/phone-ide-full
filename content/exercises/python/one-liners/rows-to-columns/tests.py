def test_wide():
    """Two rows of three become three columns of two"""
    assert columns([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]


def test_single_row():
    """One row becomes single-item columns"""
    assert columns([["a", "b"]]) == [["a"], ["b"]]


def test_lists_not_tuples():
    """Columns come back as lists"""
    assert all(type(c) is list for c in columns([[1, 2], [3, 4]]))


def test_empty():
    """No rows, no columns"""
    assert columns([]) == []
