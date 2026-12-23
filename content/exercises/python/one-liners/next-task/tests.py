def test_next_task():
    """Remove and return the smallest item of a min-heap, leaving the rest a valid heap."""
    args = [[1, 3, 2]]
    assert next_task(*args) == 1
    assert args[0] == [2, 3]
    args = [[0, 1, 5, 3]]
    assert next_task(*args) == 0
    assert args[0] == [1, 3, 5]
    args = [[4]]
    assert next_task(*args) == 4
    assert args[0] == []
