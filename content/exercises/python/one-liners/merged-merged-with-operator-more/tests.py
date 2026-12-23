def test_merged():
    """merged"""
    assert merged({"a": 1, "b": 1}, {"b": 2}) == {"a": 1, "b": 2}


def test_merged_with_operator():
    """merged_with_operator"""
    assert merged_with_operator({"a": 1, "b": 1}, {"b": 2}) == {"a": 1, "b": 2}


def test_dict_with_default_values():
    """dict_with_default_values"""
    assert dict_with_default_values(["a", "b"], 0) == {"a": 0, "b": 0}
