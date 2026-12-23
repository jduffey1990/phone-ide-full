def test_unzipped():
    """unzipped"""
    assert unzipped([(1, "x"), (2, "y")]) == [(1, 2), ("x", "y")]


def test_transpose():
    """transpose"""
    assert transpose([[1, 2], [3, 4]]) == [[1, 3], [2, 4]]


def test_dict_from_two_lists():
    """dict_from_two_lists"""
    assert dict_from_two_lists(["a", "b"], [1, 2]) == {"a": 1, "b": 2}
