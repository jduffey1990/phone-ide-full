def test_add_item():
    """In place: put item on the end."""
    args = [[1, 2], 3]
    add_item(*args)
    assert args[0] == [1, 2, 3]
    args = [[1], [2, 3]]
    add_item(*args)
    assert args[0] == [1, [2, 3]]
