def in_order(pair):
    return sorted(pair) if isinstance(pair, (list, tuple)) else pair


def test_first_two():
    """The pair sits at the front"""
    assert in_order(two_sum([2, 7, 11, 15], 9)) == [0, 1]


def test_not_itself():
    """A number is not its own partner: 3 + 3 is not allowed in [3, 2, 4]"""
    assert in_order(two_sum([3, 2, 4], 6)) == [1, 2]


def test_equal_values():
    """Two equal values at different indices are a pair"""
    assert in_order(two_sum([3, 3], 6)) == [0, 1]


def test_negatives():
    """Negative numbers"""
    assert in_order(two_sum([-1, -2, -3, -4, -5], -8)) == [2, 4]


def test_zeros():
    """Zeros at index 0 and at the end, target 0"""
    assert in_order(two_sum([0, 4, 3, 0], 0)) == [0, 3]


def test_pair_at_the_end():
    """The pair is the last two"""
    assert in_order(two_sum([1, 5, 9, 13], 22)) == [2, 3]


def test_large_values():
    """Values near a billion"""
    assert in_order(two_sum([10**9, 3, -(10**9) + 4], 4)) == [0, 2]


def test_long_list():
    """10,000 numbers, pair at the very end"""
    assert in_order(two_sum(list(range(10000)), 19997)) == [9998, 9999]
