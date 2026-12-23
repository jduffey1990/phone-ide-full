def test_only_strings():
    """Keep the items that are strings: [1, 'a', None, 'b'] -> ['a', 'b']."""
    assert only_strings([1, "a", None, "b", 2.5]) == ["a", "b"]
