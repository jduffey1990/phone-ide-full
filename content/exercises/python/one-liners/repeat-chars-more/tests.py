def test_repeat():
    """repeat"""
    assert repeat("ab", 3) == "ababab"


def test_chars():
    """chars"""
    assert chars("abc") == ["a", "b", "c"]


def test_char_code():
    """char_code"""
    assert char_code("a") == 97
