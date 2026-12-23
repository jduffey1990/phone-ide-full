def test_consecutive_runs():
    assert group_consecutive(["a", "a", "b", "a"]) == [("a", 2), ("b", 1), ("a", 1)]


def test_single_run():
    assert group_consecutive([1, 1, 1]) == [(1, 3)]


def test_no_adjacent_dupes():
    assert group_consecutive([1, 2, 3]) == [(1, 1), (2, 1), (3, 1)]


def test_empty():
    assert group_consecutive([]) == []
