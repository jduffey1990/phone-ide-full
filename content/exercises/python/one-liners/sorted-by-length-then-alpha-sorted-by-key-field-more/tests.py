PEOPLE = [{"name": "Sarah", "age": 30}, {"name": "Bobby", "age": 40}, {"name": "Alice", "age": 40}]


def test_sorted_by_length_then_alpha():
    """sorted_by_length_then_alpha"""
    assert sorted_by_length_then_alpha(["bb", "a", "ab", "c"]) == ["a", "c", "ab", "bb"]


def test_sorted_by_key_field():
    """sorted_by_key_field"""
    assert [p["name"] for p in sorted_by_key_field(PEOPLE)] == ["Alice", "Bobby", "Sarah"]


def test_sorted_string():
    """sorted_string"""
    assert sorted_string("cab") == ["a", "b", "c"]
