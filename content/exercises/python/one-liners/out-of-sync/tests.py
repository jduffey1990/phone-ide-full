def test_both_sides():
    """Missing on either side counts"""
    assert out_of_sync(["a.txt", "b.txt"], ["b.txt", "c.txt"]) == ["a.txt", "c.txt"]


def test_in_sync():
    """Same files, nothing to report"""
    assert out_of_sync(["x", "y"], ["y", "x"]) == []


def test_duplicates():
    """A name listed twice on one side is still just one name"""
    assert out_of_sync(["a", "a"], []) == ["a"]
