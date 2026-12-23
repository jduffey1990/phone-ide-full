def test_example_in_order():
    """Counts words and orders them by count, highest first"""
    out = word_freq("the cat sat on the mat the cat")
    assert list(out.items()) == [("the", 3), ("cat", 2), ("sat", 1), ("on", 1), ("mat", 1)]


def test_case_insensitive():
    """The and the are the same word"""
    assert word_freq("The the THE") == {"the": 3}


def test_ties_keep_first_seen_order():
    """Equal counts keep the order the words first appeared"""
    assert list(word_freq("b a c a b c d").items()) == [("b", 2), ("a", 2), ("c", 2), ("d", 1)]


def test_extra_whitespace_and_empty():
    """Any run of whitespace separates words, and empty text has no words"""
    assert word_freq("a   b\na") == {"a": 2, "b": 1}
    assert word_freq("") == {}
