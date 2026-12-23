def test_split_on_whitespace():
    """split_on_whitespace"""
    assert split_on_whitespace("a  b\nc") == ["a", "b", "c"]


def test_split_on_comma():
    """split_on_comma"""
    assert split_on_comma("a,b,,c") == ["a", "b", "", "c"]


def test_split_once():
    """split_once"""
    assert split_once("key: a: b") == ["key", " a: b"]
