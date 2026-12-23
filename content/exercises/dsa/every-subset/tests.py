def normalize(sets):
    return sorted(sorted(s) for s in sets)


def test_three():
    """All eight subsets of three items"""
    assert normalize(subsets([1, 2, 3])) == [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]


def test_one():
    """One item is either out or in"""
    assert normalize(subsets([5])) == [[], [5]]


def test_empty():
    """The empty list has exactly one subset, itself"""
    assert [list(s) for s in subsets([])] == [[]]


def test_count():
    """Ten items give 1,024 subsets"""
    assert len(subsets(list(range(10)))) == 1024


def test_unique():
    """No subset appears twice"""
    result = subsets(list(range(10)))
    assert len({tuple(sorted(s)) for s in result}) == 1024


def test_independent_lists():
    """Changing one returned subset does not change another"""
    result = subsets(["a", "b"])
    result[0].append("x")
    assert sum("x" in s for s in result) == 1
