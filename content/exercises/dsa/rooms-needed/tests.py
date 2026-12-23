def test_example():
    """Two meetings inside a long one, not overlapping each other"""
    assert rooms_needed([[0, 30], [5, 10], [15, 20]]) == 2


def test_back_to_back():
    """A meeting can start the moment another ends"""
    assert rooms_needed([[1, 5], [5, 10], [10, 15]]) == 1


def test_all_overlap():
    """Everything at once needs a room each"""
    assert rooms_needed([[1, 4], [2, 5], [3, 6]]) == 3


def test_unsorted():
    """Input order does not matter"""
    assert rooms_needed([[7, 10], [2, 4], [1, 8], [3, 5]]) == 3


def test_reuse_freed_room():
    """A freed room is reused, but only once its meeting has ended"""
    assert rooms_needed([[1, 10], [2, 3], [3, 4], [4, 11], [10, 12]]) == 2


def test_times_compare_as_numbers():
    """Times are ordered as numbers: 9 comes before 10 and 100"""
    assert rooms_needed([[100, 110], [10, 20], [9, 10]]) == 1


def test_none():
    """No meetings, no rooms"""
    assert rooms_needed([]) == 0
