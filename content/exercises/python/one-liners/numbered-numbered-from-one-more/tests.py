def test_numbered():
    """numbered"""
    assert numbered(["a", "b"]) == [(0, "a"), (1, "b")]


def test_numbered_from_one():
    """numbered_from_one"""
    assert numbered_from_one(["a", "b"]) == [(1, "a"), (2, "b")]


def test_zipped():
    """zipped"""
    assert zipped([1, 2, 3], ["x", "y"]) == [(1, "x"), (2, "y")]
