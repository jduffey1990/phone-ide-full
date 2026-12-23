def test_ordered():
    """A NEW list, smallest to largest. nums itself must not change."""
    args = [[3, 1, 2]]
    got = ordered(*args)
    assert got == [1, 2, 3]
    assert args[0] == [3, 1, 2]
    assert args[0] is not got
    args = [[]]
    got = ordered(*args)
    assert got == []
    assert args[0] == []
    assert args[0] is not got


def test_high_to_low():
    """A NEW list, largest to smallest. scores itself must not change."""
    args = [[3, 9, 1]]
    got = high_to_low(*args)
    assert got == [9, 3, 1]
    assert args[0] == [3, 9, 1]
    assert args[0] is not got


def test_youngest_first():
    """A NEW list of the (name, age) pairs, ordered by age."""
    args = [[("zed", 40), ("ann", 30), ("bob", 35)]]
    got = youngest_first(*args)
    assert got == [("ann", 30), ("bob", 35), ("zed", 40)]
    assert args[0] is not got
