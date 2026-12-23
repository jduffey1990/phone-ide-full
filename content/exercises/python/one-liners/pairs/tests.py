def test_pairs():
    """Every way to pick 2 items where order does not matter: [1, 2, 3] -> [(1, 2), (1, 3), (2, 3"""
    assert pairs([1, 2, 3]) == [(1, 2), (1, 3), (2, 3)]
    assert pairs(["a", "a"]) == [("a", "a")]
    assert pairs([1]) == []
