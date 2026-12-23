def test_sorted_copy():
    """sorted_copy"""
    assert (lambda a: sorted_copy(a) == [1, 2, 3] and a == [3, 1, 2])([3, 1, 2])


def test_sorted_desc():
    """sorted_desc"""
    assert sorted_desc([1, 3, 2]) == [3, 2, 1]


def test_sorted_by_length():
    """sorted_by_length"""
    assert sorted_by_length(["ccc", "a", "bb"]) == ["a", "bb", "ccc"]
