def test_sizes():
    """The number of characters in each word."""
    assert sizes(["a", "", "four"]) == [1, 0, 4]
