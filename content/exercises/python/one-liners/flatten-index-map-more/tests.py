def test_flatten():
    """flatten"""
    assert flatten([[1, 2], [3]]) == [1, 2, 3]


def test_index_map():
    """index_map"""
    assert index_map(["a", "b"]) == {"a": 0, "b": 1}


def test_lengths_set():
    """lengths_set"""
    assert lengths_set(["a", "bb", "cc"]) == {1, 2}
