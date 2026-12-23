def test_init_and_last():
    """init_and_last"""
    assert init_and_last([1, 2, 3]) == ([1, 2], 3)


def test_swapped():
    """swapped"""
    assert swapped(1, 2) == (2, 1)
