def test_sorted_case_insensitive():
    """sorted_case_insensitive"""
    assert sorted_case_insensitive(["b", "A", "c"]) == ["A", "b", "c"]


def test_sorted_by_second():
    """sorted_by_second"""
    assert sorted_by_second([("a", 3), ("b", 1)]) == [("b", 1), ("a", 3)]


def test_sorted_by_second_no_lambda():
    """sorted_by_second_no_lambda"""
    assert sorted_by_second_no_lambda([("a", 3), ("b", 1)]) == [("b", 1), ("a", 3)]
