def test_take_last():
    """Remove the last element and return it."""
    args = [[1, 2, 3]]
    assert take_last(*args) == 3
    assert args[0] == [1, 2]


def test_take_first():
    """Remove the first element and return it."""
    args = [[1, 2, 3]]
    assert take_first(*args) == 1
    assert args[0] == [2, 3]
