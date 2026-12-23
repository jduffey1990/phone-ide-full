def test_biggest():
    """The highest number."""
    assert biggest([4, -2, 9]) == 9


def test_longest_word():
    """The word with the most characters (the first one, on a tie). No sorting."""
    assert longest_word(["hi", "zebra", "apple", "ox"]) == "zebra"
