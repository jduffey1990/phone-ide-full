PANGRAM = "The quick brown fox jumps over the lazy dog"


def test_missing_letters():
    """The letters a to z that the text never uses (in either case), in alphabetical order. Do no"""
    assert missing_letters("Hello") == "abcdfgijkmnpqrstuvwxyz"
    assert missing_letters(PANGRAM) == ""
    assert missing_letters("") == "abcdefghijklmnopqrstuvwxyz"
