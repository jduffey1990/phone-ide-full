def test_run_in_the_middle():
    """The best run sits in the middle: 4 - 1 + 2 + 1"""
    assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6


def test_single_number():
    """A single number is its own run"""
    assert max_subarray([1]) == 1


def test_single_negative():
    """A single negative is still the answer: the run cannot be empty"""
    assert max_subarray([-5]) == -5


def test_whole_list():
    """The whole list when crossing the one negative pays off"""
    assert max_subarray([5, 4, -1, 7, 8]) == 23


def test_all_negative():
    """All negative: the least negative number, not 0"""
    assert max_subarray([-3, -2, -5]) == -2


def test_all_zeros():
    """All zeros sum to 0"""
    assert max_subarray([0, 0, 0]) == 0


def test_cross_a_dip():
    """A dip is worth crossing: 3 - 1 + 3"""
    assert max_subarray([-1, 3, -1, 3]) == 5


def test_long_list():
    """100,000 ones"""
    assert max_subarray([1] * 100000) == 100000
