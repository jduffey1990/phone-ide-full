def test_center_with():
    """center_with"""
    assert center_with("ab", 6, "*") == "**ab**"


def test_zero_fill():
    """zero_fill"""
    assert zero_fill("7", 3) == "007"


def test_contains_sub():
    """contains_sub"""
    assert contains_sub("hello", "ell") is True and contains_sub("hello", "z") is False
