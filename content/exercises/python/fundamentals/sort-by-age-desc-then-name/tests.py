PEOPLE = [{"name": "Sarah", "age": 30}, {"name": "Bobby", "age": 40}, {"name": "Alice", "age": 40}]


def test_sort_by_age_desc_then_name():
    """sort_by_age_desc_then_name"""
    assert [p["name"] for p in sort_by_age_desc_then_name(PEOPLE)] == ["Alice", "Bobby", "Sarah"]
