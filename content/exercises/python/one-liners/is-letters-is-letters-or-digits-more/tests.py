def test_is_letters():
    """is_letters"""
    assert is_letters("abc") is True and is_letters("ab1") is False


def test_is_letters_or_digits():
    """is_letters_or_digits"""
    assert is_letters_or_digits("ab1") is True and is_letters_or_digits("a b") is False


def test_is_all_whitespace():
    """is_all_whitespace"""
    assert is_all_whitespace(" \n") is True and is_all_whitespace(" a") is False
