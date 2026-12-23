def test_orderings():
    """Every possible ordering of all the items, as tuples: [1, 2] -> [(1, 2), (2, 1)]."""
    assert orderings([1, 2, 3]) == [(1, 2, 3), (1, 3, 2), (2, 1, 3), (2, 3, 1), (3, 1, 2), (3, 2, 1)]
    assert orderings([1, 2]) == [(1, 2), (2, 1)]
    assert orderings([]) == [()]
