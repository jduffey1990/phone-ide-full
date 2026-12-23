def products(nums):
    result = product_except_self(nums)
    return list(result) if isinstance(result, (list, tuple)) else result


def test_four_numbers():
    """Each position is the product of the other three"""
    assert products([1, 2, 3, 4]) == [24, 12, 8, 6]


def test_two_numbers():
    """With two numbers, each gets the other"""
    assert products([2, 3]) == [3, 2]


def test_one_zero():
    """One zero: only its own position is non-zero"""
    assert products([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]


def test_zero_at_the_front():
    """A zero at the front leaves the product of the rest there"""
    assert products([0, 4, 5]) == [20, 0, 0]


def test_two_zeros():
    """Two zeros make every position 0"""
    assert products([0, 0]) == [0, 0]


def test_negatives():
    """Signs follow the numbers left in the product"""
    assert products([-2, -3, 4]) == [-12, -8, 6]


def test_repeated_values():
    """Equal values are still separate positions"""
    assert products([2, 2, 2]) == [4, 4, 4]


def test_single_element():
    """A single element leaves an empty product, which is 1"""
    assert products([5]) == [1]


def test_long_list():
    """100,000 numbers"""
    assert products([1] * 100000) == [1] * 100000
