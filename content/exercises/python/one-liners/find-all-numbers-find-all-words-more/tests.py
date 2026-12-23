def test_find_all_numbers():
    """find_all_numbers"""
    assert find_all_numbers("a1b22") == ["1", "22"]


def test_find_all_words():
    """find_all_words"""
    assert find_all_words("hi, there!") == ["hi", "there"]


def test_first_number_or_none():
    """first_number_or_none"""
    assert first_number_or_none("ab12cd3") == "12" and first_number_or_none("abc") is None
