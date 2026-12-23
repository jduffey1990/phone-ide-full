def test_keys_list():
    """keys_list"""
    assert keys_list({"a": 1, "b": 2}) == ["a", "b"]


def test_values_list():
    """values_list"""
    assert values_list({"a": 1, "b": 2}) == [1, 2]


def test_items_list():
    """items_list"""
    assert items_list({"a": 1}) == [("a", 1)]
