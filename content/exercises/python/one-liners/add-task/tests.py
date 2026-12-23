def test_add_task():
    """In place, in O(log n): add item to a list that is already a min-heap, keeping it a heap. N"""
    args = [[1, 3, 5], 0]
    add_task(*args)
    assert args[0] == [0, 1, 5, 3]
    args = [[1, 3, 5], 4]
    add_task(*args)
    assert args[0] == [1, 3, 5, 4]
    args = [[], 2]
    add_task(*args)
    assert args[0] == [2]
