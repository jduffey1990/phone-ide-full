def test_spreads_from_one_corner():
    """Rot from one corner takes as long as the farthest orange is away"""
    assert oranges_rotting([[2, 1, 1], [1, 1, 0], [0, 1, 1]]) == 4


def test_stranded_orange():
    """A fresh orange cut off by empty cells makes the answer -1"""
    assert oranges_rotting([[2, 1, 1], [0, 1, 1], [1, 0, 1]]) == -1


def test_no_fresh_oranges():
    """With no fresh oranges the answer is 0 minutes"""
    assert oranges_rotting([[0, 2]]) == 0


def test_empty_cell_only():
    """A grid with no oranges at all takes 0 minutes"""
    assert oranges_rotting([[0]]) == 0


def test_fresh_with_no_rotten():
    """A fresh orange with nothing rotten in the grid never rots"""
    assert oranges_rotting([[1]]) == -1


def test_no_extra_minute_at_the_end():
    """The count stops the minute the last orange rots"""
    assert oranges_rotting([[2, 1]]) == 1


def test_two_sources_spread_together():
    """Two rotten oranges spread in the same minutes, not one after the other"""
    assert oranges_rotting([[2, 1, 1, 1, 2]]) == 2


def test_nearest_source_wins():
    """Each orange rots when the nearest rotten one reaches it"""
    assert oranges_rotting([[2, 1, 1], [1, 1, 1], [1, 1, 2]]) == 2


def test_diagonal_does_not_spread():
    """Rot does not cross a corner"""
    assert oranges_rotting([[2, 0], [0, 1]]) == -1


def test_path_around_a_gap():
    """Rot goes the long way around empty cells"""
    assert oranges_rotting([[2, 0, 1], [1, 0, 1], [1, 1, 1]]) == 6
