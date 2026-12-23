def test_best_pair_is_not_the_widest():
    """The best pair is neither the widest nor the two tallest"""
    assert max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49


def test_two_walls():
    """Two walls are the only container"""
    assert max_area([1, 1]) == 1


def test_shorter_wall_sets_the_level():
    """The shorter wall sets the water level"""
    assert max_area([3, 100]) == 3


def test_increasing():
    """Rising heights: 2 and 5 hold more than 4 and 5"""
    assert max_area([1, 2, 3, 4, 5]) == 6


def test_decreasing():
    """Falling heights mirror the rising case"""
    assert max_area([5, 4, 3, 2, 1]) == 6


def test_tall_neighbors():
    """Two tall neighbors beat a wide pair of short walls"""
    assert max_area([1, 2, 50, 50, 2, 1]) == 50


def test_wide_beats_tall():
    """A wide pair of short walls beats two tall neighbors"""
    assert max_area([5, 1, 9, 9, 1, 5]) == 25


def test_zero_height():
    """A wall of height 0 holds nothing"""
    assert max_area([0, 2]) == 0


def test_equal_walls():
    """Equal walls: the widest pair wins"""
    assert max_area([4, 4, 4, 4]) == 12


def test_many_walls():
    """100,000 walls finish in time"""
    assert max_area([1] * 100000) == 99999
