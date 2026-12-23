def test_equal_length():
    """Strict alternation"""
    assert interleave([1, 2], ["x", "y"]) == [1, "x", 2, "y"]


def test_first_longer():
    """The rest of the first feed follows"""
    assert interleave([1, 2, 3, 4], ["x"]) == [1, "x", 2, 3, 4]


def test_second_longer():
    """The rest of the second feed follows"""
    assert interleave([1], ["x", "y", "z"]) == [1, "x", "y", "z"]


def test_one_empty():
    """An empty feed contributes nothing"""
    assert interleave([], ["x", "y"]) == ["x", "y"]
