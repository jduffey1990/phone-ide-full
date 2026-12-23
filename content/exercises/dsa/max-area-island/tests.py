def test_largest_of_two():
    """Two islands of the same size report that size"""
    assert max_area_of_island([[1, 1, 0, 0], [1, 0, 0, 1], [0, 0, 1, 1]]) == 3


def test_plus_shape():
    """A plus shape counts every arm, not one path through it"""
    assert max_area_of_island([[0, 1, 0], [1, 1, 1], [0, 1, 0]]) == 5


def test_single_cell():
    """One land cell has area 1"""
    assert max_area_of_island([[0, 0, 0], [0, 1, 0], [0, 0, 0]]) == 1


def test_no_land():
    """A grid of water has area 0"""
    assert max_area_of_island([[0, 0], [0, 0]]) == 0


def test_all_land():
    """A grid of land is one island covering every cell"""
    assert max_area_of_island([[1, 1, 1], [1, 1, 1]]) == 6


def test_diagonals_do_not_connect():
    """Cells touching only at a corner are not added together"""
    assert max_area_of_island([[1, 0], [0, 1]]) == 1


def test_largest_is_found_last():
    """The largest island can be the last one scanned"""
    assert max_area_of_island([[1, 0, 1, 1], [0, 0, 0, 0], [1, 1, 1, 1]]) == 4


def test_largest_is_found_first():
    """A smaller island scanned later does not replace the best"""
    assert max_area_of_island([[1, 1, 1, 0], [0, 0, 0, 0], [1, 0, 1, 1]]) == 3


def test_ring():
    """A ring is counted once all the way around"""
    assert max_area_of_island([[1, 1, 1], [1, 0, 1], [1, 1, 1]]) == 8
