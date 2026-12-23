def test_sort_by_count_desc_then_alpha():
    """sort_by_count_desc_then_alpha"""
    assert sort_by_count_desc_then_alpha(["b", "a", "b", "a", "c"]) == [("a", 2), ("b", 2), ("c", 1)]
