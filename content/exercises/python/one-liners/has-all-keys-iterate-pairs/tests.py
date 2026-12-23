def test_has_all_keys():
    """has_all_keys"""
    assert has_all_keys({"a": 1, "b": 2}, ["a", "b"]) is True and has_all_keys({"a": 1}, ["a", "b"]) is False


def test_iterate_pairs():
    """iterate_pairs"""
    assert iterate_pairs({"a": 1, "b": 2}) == ["a=1", "b=2"]
