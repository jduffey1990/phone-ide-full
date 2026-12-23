def test_preserves_first_seen_order():
    assert dedupe([3, 1, 3, 2, 1]) == [3, 1, 2]


def test_strings():
    assert dedupe(["a", "a", "b", "a", "c"]) == ["a", "b", "c"]


def test_empty():
    assert dedupe([]) == []
