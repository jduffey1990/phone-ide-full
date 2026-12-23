def test_clone():
    """Return a new list with the same elements. Changing it must not change items."""
    args = [[1, 2, 3]]
    got = clone(*args)
    assert got == [1, 2, 3]
    assert args[0] is not got
