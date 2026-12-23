def test_neighbors():
    """Each item with the one after it: [1, 2, 3] -> [(1, 2), (2, 3)]. No slicing, no indexing."""
    assert neighbors([1, 2, 3]) == [(1, 2), (2, 3)]
    assert neighbors([4, 4]) == [(4, 4)]
    assert neighbors([1]) == []
    assert neighbors([]) == []
