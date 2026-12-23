def test_replaced_not_removed():
    """Negatives become 0 in place, the list keeps its length"""
    assert floor_at_zero([3, -2, 0, 5]) == [3, 0, 0, 5]


def test_all_negative():
    """All negative gives all zeros"""
    assert floor_at_zero([-1, -9]) == [0, 0]


def test_empty():
    """Empty stays empty"""
    assert floor_at_zero([]) == []
