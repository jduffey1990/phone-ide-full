def _separated_pair():
    """100,000 multiples of 3, with the two middle values nudged up by 1.

    Only those two add up to a target that is 2 more than a multiple of 3.
    """
    numbers = [3 * i for i in range(100000)]
    numbers[49999] += 1
    numbers[50000] += 1
    return numbers, numbers[49999] + numbers[50000]


def test_positions_count_from_one():
    """Positions count from 1: the first two numbers are [1, 2]"""
    assert two_sum_sorted([2, 7, 11, 15], 9) == [1, 2]


def test_first_and_last():
    """The pair is the two ends"""
    assert two_sum_sorted([2, 3, 4], 6) == [1, 3]


def test_pair_in_the_middle():
    """Both ends have to move in to reach the pair"""
    assert two_sum_sorted([1, 3, 4, 6, 20], 10) == [3, 4]


def test_last_two():
    """The pair is the last two numbers"""
    assert two_sum_sorted([1, 2, 3, 40, 50], 90) == [4, 5]


def test_negative_numbers():
    """A negative number and zero"""
    assert two_sum_sorted([-1, 0], -1) == [1, 2]


def test_equal_values():
    """Two equal neighbors are a pair"""
    assert two_sum_sorted([1, 2, 3, 4, 4, 9, 56, 90], 8) == [4, 5]


def test_not_itself():
    """A number is not its own partner: 4 + 4 is not allowed in [1, 4, 7]"""
    assert two_sum_sorted([1, 4, 7], 8) == [1, 3]


def test_long_list():
    """100,000 numbers with the pair in the middle finish in time"""
    numbers, target = _separated_pair()
    assert two_sum_sorted(numbers, target) == [50000, 50001]
