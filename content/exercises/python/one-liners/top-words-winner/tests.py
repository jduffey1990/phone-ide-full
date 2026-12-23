def test_top_words():
    """The n most frequent words as (word, count) pairs, most frequent first, earliest seen first"""
    assert top_words(["a", "b", "a", "c", "b", "a"], 2) == [("a", 3), ("b", 2)]
    assert top_words(["x", "y", "y", "x", "z"], 2) == [("x", 2), ("y", 2)]
    assert top_words(["solo"], 5) == [("solo", 1)]
    assert top_words([], 3) == []


def test_winner():
    """The single name that appears most often (the earliest seen, on a tie). votes is never empt"""
    assert winner(["ann", "bob", "bob"]) == "bob"
    assert winner(["x", "y", "y", "x"]) == "x"
    assert winner(["solo"]) == "solo"
