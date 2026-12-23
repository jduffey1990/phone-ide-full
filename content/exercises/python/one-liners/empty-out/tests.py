def test_empty_out():
    """In place: delete every element."""
    args = [[1, 2, 3]]
    empty_out(*args)
    assert args[0] == []
