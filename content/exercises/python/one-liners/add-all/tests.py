def test_add_all():
    """In place: put every element of more on the end, flat. ([1], [2, 3]) -> [1, 2, 3]."""
    args = [[1], [2, 3]]
    add_all(*args)
    assert args[0] == [1, 2, 3]
    args = [[], []]
    add_all(*args)
    assert args[0] == []
