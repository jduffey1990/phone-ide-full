def test_sort_by_custom_order():
    """sort_by_custom_order"""
    assert sort_by_custom_order(["c", "a", "b"], ["b", "c", "a"]) == ["b", "c", "a"]
