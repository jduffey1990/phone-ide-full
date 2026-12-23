def test_lowercase_alphabet():
    """lowercase_alphabet"""
    assert lowercase_alphabet() == "abcdefghijklmnopqrstuvwxyz"


def test_uppercase_alphabet():
    """uppercase_alphabet"""
    assert uppercase_alphabet() == "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def test_digit_chars():
    """digit_chars"""
    assert digit_chars() == "0123456789"
