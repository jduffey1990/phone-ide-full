def test_has_duplicates():
    """has_duplicates"""
    assert has_duplicates([1, 1]) is True and has_duplicates([1, 2]) is False


def test_common_sorted():
    """common_sorted"""
    assert common_sorted([3, 1, 2], [2, 3, 4]) == [2, 3]


def test_hashable_set():
    """hashable_set"""
    assert {hashable_set([1, 2])} == {frozenset({1, 2})}
