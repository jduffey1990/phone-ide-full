def test_is_anagram():
    """is_anagram"""
    assert is_anagram("listen", "silent") and not is_anagram("a", "ab")
