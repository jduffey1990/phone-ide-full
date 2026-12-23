def test_evens_with_filter():
    """evens_with_filter"""
    assert evens_with_filter([1, 2, 3, 4]) == [2, 4]


def test_truthy_with_filter():
    """truthy_with_filter"""
    assert truthy_with_filter([0, 1, "", "a", None]) == [1, "a"]
