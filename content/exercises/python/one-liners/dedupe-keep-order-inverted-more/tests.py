def test_dedupe_keep_order():
    """dedupe_keep_order"""
    assert dedupe_keep_order([3, 1, 3, 2, 1]) == [3, 1, 2]


def test_inverted():
    """inverted"""
    assert inverted({"a": 1, "b": 2}) == {1: "a", 2: "b"}


def test_filtered():
    """filtered"""
    assert filtered({"a": 1, "b": 5, "c": 3}, 3) == {"b": 5, "c": 3}
