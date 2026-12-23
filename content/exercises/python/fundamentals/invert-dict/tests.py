def test_groups_shared_values():
    assert invert({"a": 1, "b": 2, "c": 1}) == {1: ["a", "c"], 2: ["b"]}


def test_keys_lists_are_sorted():
    out = invert({"z": 1, "a": 1})
    assert out == {1: ["a", "z"]}


def test_empty():
    assert invert({}) == {}
