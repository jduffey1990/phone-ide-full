def test_add_sorted():
    """In place: put x into the sorted list at the spot that keeps it sorted. No sorting."""
    args = [[1, 3, 5], 4]
    add_sorted(*args)
    assert args[0] == [1, 3, 4, 5]
    args = [[1, 3, 5], 0]
    add_sorted(*args)
    assert args[0] == [0, 1, 3, 5]
    args = [[1, 3], 9]
    add_sorted(*args)
    assert args[0] == [1, 3, 9]
    args = [[], 1]
    add_sorted(*args)
    assert args[0] == [1]
