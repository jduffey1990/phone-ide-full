def test_spare_hours_spread_over_piles():
    """Four piles in eight hours"""
    assert min_eating_speed([3, 6, 7, 11], 8) == 4


def test_one_hour_per_pile():
    """One hour per pile: the speed is the biggest pile"""
    assert min_eating_speed([30, 11, 23, 4, 20], 5) == 30


def test_one_spare_hour():
    """One spare hour lets the biggest pile take two"""
    assert min_eating_speed([30, 11, 23, 4, 20], 6) == 23


def test_partial_hour_counts_as_a_whole():
    """A pile left partly eaten still costs a whole hour"""
    assert min_eating_speed([10], 3) == 4


def test_answer_below_the_smallest_pile():
    """The answer can be slower than the smallest pile"""
    assert min_eating_speed([2, 2], 8) == 1


def test_speed_of_one():
    """Speed 1 when the hours cover every banana"""
    assert min_eating_speed([1, 1, 1, 1], 4) == 1


def test_extra_hours_beyond_one_each():
    """Hours beyond one per banana cannot push the speed below 1"""
    assert min_eating_speed([3], 100) == 1


def test_a_billion_bananas():
    """A pile of a billion bananas in two hours"""
    assert min_eating_speed([1000000000], 2) == 500000000


def test_many_big_piles():
    """A thousand big piles"""
    assert min_eating_speed([1000000000] * 1000, 3000) == 333333334
