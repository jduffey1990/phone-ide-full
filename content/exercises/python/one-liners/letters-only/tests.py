def test_letters_only():
    """Keep the strings made entirely of letters."""
    assert letters_only(["abc", "ab1", "", "a b", "Zed"]) == ["abc", "Zed"]
