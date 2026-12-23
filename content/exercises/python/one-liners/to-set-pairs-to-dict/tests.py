def test_to_set():
    """to_set"""
    assert to_set("aab") == {"a", "b"}


def test_pairs_to_dict():
    """pairs_to_dict"""
    assert pairs_to_dict([("a", 1), ("b", 2)]) == {"a": 1, "b": 2}
