def test_alphabet_position():
    """Where a lowercase letter sits in the alphabet, counting from 0: 'a' -> 0, 'c' -> 2."""
    assert alphabet_position("a") == 0
    assert alphabet_position("c") == 2
    assert alphabet_position("z") == 25
