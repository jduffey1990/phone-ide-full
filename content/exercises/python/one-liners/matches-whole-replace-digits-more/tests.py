def test_matches_whole():
    """matches_whole"""
    assert matches_whole("abc123", r"[a-z]+\d+") is True and matches_whole("abc123!", r"[a-z]+\d+") is False


def test_replace_digits():
    """replace_digits"""
    assert replace_digits("a1b22", "#") == "a#b#"


def test_split_on_non_alnum():
    """split_on_non_alnum"""
    assert split_on_non_alnum("a, b;c") == ["a", "b", "c"]
