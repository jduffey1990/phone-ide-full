def test_backwards():
    """A NEW list in back-to-front order, without slicing. items itself must not change."""
    args = [[1, 2, 3]]
    got = backwards(*args)
    assert got == [3, 2, 1]
    assert args[0] == [1, 2, 3]
    assert args[0] is not got
