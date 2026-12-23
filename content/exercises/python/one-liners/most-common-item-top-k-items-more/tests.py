def test_most_common_item():
    """most_common_item"""
    assert most_common_item([1, 2, 2, 3]) == 2


def test_top_k_items():
    """top_k_items"""
    assert top_k_items([1, 1, 1, 2, 2, 3], 2) == [1, 2]


def test_word_frequencies():
    """word_frequencies"""
    assert word_frequencies("The the cat") == {"the": 2, "cat": 1}
