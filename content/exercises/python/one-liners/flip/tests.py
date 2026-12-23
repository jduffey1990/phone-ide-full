def test_flip():
    """In place: turn the order back to front."""
    args = [[1, 2, 3]]
    flip(*args)
    assert args[0] == [3, 2, 1]
