def test_scattered_run():
    """A run scattered through the list is found: 1, 2, 3, 4"""
    assert longest_consecutive([100, 4, 200, 1, 3, 2]) == 4


def test_empty():
    """An empty list has no run"""
    assert longest_consecutive([]) == 0


def test_single():
    """One number is a run of 1"""
    assert longest_consecutive([7]) == 1


def test_duplicates_count_once():
    """A repeated value does not lengthen the run"""
    assert longest_consecutive([1, 2, 0, 1]) == 3


def test_whole_list_is_one_run():
    """Every value belongs to one run, with a repeat"""
    assert longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9


def test_no_neighbors():
    """Values with gaps between them are runs of 1"""
    assert longest_consecutive([10, 30, 20]) == 1


def test_run_across_zero():
    """A run crosses from negative to positive"""
    assert longest_consecutive([1, -1, 5, 0, -2]) == 4


def test_longer_run_wins():
    """The longer of two runs wins, wherever it sits"""
    assert longest_consecutive([9, 10, 11, 1, 2, 3, 4]) == 4


def test_double_digit_values():
    """9, 10, 11 are consecutive as numbers"""
    assert longest_consecutive([10, 9, 11]) == 3


def test_one_long_run():
    """50,000 values in one run finish in time"""
    assert longest_consecutive(list(range(50000, 0, -1))) == 50000
