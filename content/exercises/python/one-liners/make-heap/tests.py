def test_make_heap():
    """In place, in O(n): rearrange nums into a min-heap, smallest at index 0."""
    args = [[3, 2, 1]]
    make_heap(*args)
    assert args[0] == [1, 2, 3]
    args = [[2, 1, 3, 4]]
    make_heap(*args)
    assert args[0] == [1, 2, 3, 4]
    args = [[7]]
    make_heap(*args)
    assert args[0] == [7]
    args = [[]]
    make_heap(*args)
    assert args[0] == []
