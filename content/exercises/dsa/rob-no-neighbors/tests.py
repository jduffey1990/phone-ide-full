def test_example():
    """Every other house: 2 + 9 + 1"""
    assert best_take([2, 7, 9, 3, 1]) == 12


def test_skip_two_in_a_row():
    """The best can skip two houses in a row: 2 + 2"""
    assert best_take([2, 1, 1, 2]) == 4


def test_greedy_largest_fails():
    """Taking the largest first is not best: 5 + 5 beats 6"""
    assert best_take([5, 6, 5]) == 10


def test_three_beat_two():
    """Three smaller houses beat the two largest: 3 + 4 + 6"""
    assert best_take([3, 5, 4, 1, 6]) == 13


def test_no_houses():
    """No houses, nothing to take"""
    assert best_take([]) == 0


def test_one_house():
    """One house is taken"""
    assert best_take([4]) == 4


def test_two_houses():
    """Two houses: only the larger one"""
    assert best_take([4, 9]) == 9
