def test_three():
    """Six orderings of three items"""
    expected = [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
    assert sorted(list(p) for p in orderings([1, 2, 3])) == expected


def test_two():
    """Two items go both ways round"""
    assert sorted(list(p) for p in orderings(["a", "b"])) == [["a", "b"], ["b", "a"]]


def test_empty():
    """The empty list has one ordering"""
    assert [list(p) for p in orderings([])] == [[]]


def test_count():
    """Six items give 720 orderings"""
    assert len(orderings(list("abcdef"))) == 720


def test_unique():
    """No ordering appears twice"""
    assert len({tuple(p) for p in orderings(list("abcdef"))}) == 720


def test_each_uses_everything():
    """Every ordering uses every item once"""
    assert [sorted(p) for p in orderings([3, 1, 2])] == [[1, 2, 3]] * 6
