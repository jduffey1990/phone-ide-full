def test_keys_sorted():
    """keys_sorted"""
    assert keys_sorted({"b": 1, "a": 2}) == ["a", "b"]


def test_items_sorted_by_key():
    """items_sorted_by_key"""
    assert items_sorted_by_key({"b": 1, "a": 2}) == [("a", 2), ("b", 1)]


def test_items_sorted_by_value():
    """items_sorted_by_value"""
    assert items_sorted_by_value({"a": 3, "b": 1}) == [("b", 1), ("a", 3)]
