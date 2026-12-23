def test_split_fields():
    """Break the text at any run of commas, semicolons and/or whitespace, in one call: 'a, b;c  d"""
    assert split_fields("a, b;c  d") == ["a", "b", "c", "d"]
    assert split_fields("x;;y") == ["x", "y"]
    assert split_fields("one") == ["one"]
