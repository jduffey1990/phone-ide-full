def test_key_of_max_value():
    """key_of_max_value"""
    assert key_of_max_value({"a": 1, "b": 5, "c": 2}) == "b"


def test_keys_by_value_desc():
    """keys_by_value_desc"""
    assert keys_by_value_desc({"a": 1, "b": 5, "c": 2}) == ["b", "c", "a"]


def test_sum_values():
    """sum_values"""
    assert sum_values({"a": 1, "b": 2}) == 3
