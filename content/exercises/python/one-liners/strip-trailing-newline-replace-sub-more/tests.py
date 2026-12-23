def test_strip_trailing_newline():
    """strip_trailing_newline"""
    assert strip_trailing_newline("  a\n") == "  a"


def test_replace_sub():
    """replace_sub"""
    assert replace_sub("a-b-c", "-", "+") == "a+b+c"


def test_replace_first_only():
    """replace_first_only"""
    assert replace_first_only("aaa", "a", "b") == "baa"
