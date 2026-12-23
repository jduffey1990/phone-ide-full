def test_chars():
    """The word as a list of its characters. No comprehension."""
    assert chars("abc") == ["a", "b", "c"]
    assert chars("") == []
