def test_last_n():
    """A NEW list of the final n items, by pushing everything through a container that only holds"""
    args = [[1, 2, 3, 4, 5], 3]
    got = last_n(*args)
    assert got == [3, 4, 5]
    assert args[0] is not got
    args = [[1, 2], 5]
    got = last_n(*args)
    assert got == [1, 2]
    assert args[0] is not got
    args = [[1, 2, 3], 0]
    got = last_n(*args)
    assert got == []
    assert args[0] is not got
