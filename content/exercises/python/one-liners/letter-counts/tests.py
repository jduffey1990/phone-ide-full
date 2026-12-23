def test_letter_counts():
    """How many times each character appears: 'banana' -> {'b': 1, 'a': 3, 'n': 2}. No loop."""
    assert letter_counts("banana") == {"b": 1, "a": 3, "n": 2}
    assert letter_counts("") == {}
