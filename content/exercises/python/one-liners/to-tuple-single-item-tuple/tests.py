def test_to_tuple():
    """to_tuple"""
    assert to_tuple([1, 2]) == (1, 2)


def test_single_item_tuple():
    """single_item_tuple"""
    assert single_item_tuple(5) == (5,)
