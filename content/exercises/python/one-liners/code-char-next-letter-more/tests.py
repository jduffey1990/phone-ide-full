def test_code_char():
    """code_char"""
    assert code_char(97) == "a"


def test_next_letter():
    """next_letter"""
    assert next_letter("a") == "b"


def test_letter_index():
    """letter_index"""
    assert letter_index("a") == 0 and letter_index("z") == 25
