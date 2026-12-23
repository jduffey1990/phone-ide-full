def test_names_by_priority():
    """names_by_priority"""
    assert names_by_priority([(2, "b"), (1, "a"), (3, "c")]) == ["a", "b", "c"]
