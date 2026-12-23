def test_cut_in_line():
    """In place: put person at the very front."""
    args = [["b", "c"], "a"]
    cut_in_line(*args)
    assert args[0] == ["a", "b", "c"]
    args = [[], "a"]
    cut_in_line(*args)
    assert args[0] == ["a"]


def test_slot_in():
    """In place: put item at index i, shifting the rest right."""
    args = [[1, 2, 4], 2, 3]
    slot_in(*args)
    assert args[0] == [1, 2, 3, 4]
