def test_strip_punctuation():
    """Remove every ASCII punctuation character (underscore included), keeping letters, digits an"""
    assert strip_punctuation("Hello, world! (ok)") == "Hello world ok"
    assert strip_punctuation("snake_case: done.") == "snakecase done"
    assert strip_punctuation("plain 123") == "plain 123"
