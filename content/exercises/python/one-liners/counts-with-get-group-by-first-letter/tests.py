def test_counts_with_get():
    """counts_with_get"""
    assert counts_with_get("abca") == {"a": 2, "b": 1, "c": 1}


def test_group_by_first_letter():
    """group_by_first_letter"""
    assert group_by_first_letter(["apple", "bean", "avocado"]) == {"a": ["apple", "avocado"], "b": ["bean"]}
