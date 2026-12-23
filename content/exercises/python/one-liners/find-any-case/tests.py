def test_find_any_case():
    """Every occurrence of word in the text whatever its casing, spelled as it appears: ('The THE"""
    assert find_any_case("The the THE then", "the") == ["The", "the", "THE", "the"]
    assert find_any_case("abc", "x") == []
