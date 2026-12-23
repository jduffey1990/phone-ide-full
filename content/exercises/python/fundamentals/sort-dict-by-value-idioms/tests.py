def test_sort_dict_by_value():
    """sort_dict_by_value"""
    assert list(sort_dict_by_value({"a": 3, "b": 1, "c": 2}).items()) == [("b", 1), ("c", 2), ("a", 3)]
