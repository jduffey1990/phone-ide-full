def test_delete_value():
    """In place: delete the first occurrence of value (by value, not by index)."""
    args = [[5, 1, 5, 2], 5]
    delete_value(*args)
    assert args[0] == [1, 5, 2]
    args = [[0, 1, 2], 1]
    delete_value(*args)
    assert args[0] == [0, 2]
