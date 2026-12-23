def test_flatten():
    """One flat list of every item in every row, in order: [[1, 2], [], [3]] -> [1, 2, 3]. No nes"""
    assert flatten([[1, 2], [], [3]]) == [1, 2, 3]
    assert flatten([]) == []
    assert flatten([["a"], ["b", "c"]]) == ["a", "b", "c"]
