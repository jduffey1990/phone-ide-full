def test_whitespace_only():
    """Keep the non-empty strings that are nothing but whitespace."""
    assert whitespace_only(["  ", "", "\t\n", " a "]) == ["  ", "\t\n"]
