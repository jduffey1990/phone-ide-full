def test_lines_of():
    """Break the text into its lines, no line endings kept, no empty string from a final newline."""
    assert lines_of("a\nb\n") == ["a", "b"]
    assert lines_of("x\r\ny") == ["x", "y"]
