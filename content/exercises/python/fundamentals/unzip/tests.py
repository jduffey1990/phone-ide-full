def test_unzip():
    """unzip"""
    assert unzip([(1, "a"), (2, "b")]) == ([1, 2], ["a", "b"])
