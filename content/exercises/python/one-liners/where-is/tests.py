def test_where_is():
    """Index of the first occurrence of sub in text, or -1 if it is not there."""
    assert where_is("hello world", "o") == 4
    assert where_is("hello", "z") == -1
