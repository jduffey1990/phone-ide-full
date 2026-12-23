def test_example():
    """Skips items to find 2, 3, 7, 18"""
    assert longest_rising([10, 9, 2, 5, 3, 7, 101, 18]) == 4


def test_all_equal():
    """Equal numbers do not count as rising"""
    assert longest_rising([7, 7, 7, 7]) == 1


def test_repeat_in_the_middle():
    """A repeated number is used once: 1, 2, 3"""
    assert longest_rising([1, 2, 2, 3]) == 3


def test_dip_then_rise():
    """A later, lower start can still win: 0, 1, 2, 3"""
    assert longest_rising([0, 1, 0, 3, 2, 3]) == 4


def test_smaller_number_does_not_extend():
    """A smaller number late on does not make a longer run: 3, 8, 9"""
    assert longest_rising([4, 10, 4, 3, 8, 9]) == 3


def test_empty():
    """An empty list has length 0"""
    assert longest_rising([]) == 0


def test_single():
    """A single number is a subsequence of length 1"""
    assert longest_rising([5]) == 1


def test_falling():
    """A falling list has no pair that rises"""
    assert longest_rising([5, 4, 3]) == 1
