def top(nums, k):
    result = top_k_frequent(nums, k)
    return sorted(result) if isinstance(result, (list, tuple)) else result


def test_two_most_frequent():
    """The two most frequent of three values"""
    assert top([1, 1, 1, 2, 2, 3], 2) == [1, 2]


def test_single_value():
    """A single value"""
    assert top([1], 1) == [1]


def test_most_frequent_comes_last():
    """The most frequent value can be the last one seen"""
    assert top([4, 4, 4, 5, 5, 6, 6, 6, 6], 1) == [6]


def test_frequency_not_size():
    """Frequency decides, not how large the value is"""
    assert top([-1, -1, 2], 1) == [-1]


def test_three_of_four():
    """Three of four values, dropping the rarest"""
    assert top([1, 2, 2, 3, 3, 3, 4, 4, 4, 4], 3) == [2, 3, 4]


def test_zero_is_a_value():
    """0 is a value like any other"""
    assert top([3, 0, 1, 0], 1) == [0]


def test_k_is_every_value():
    """K equal to the number of distinct values returns them all"""
    assert top([5, 3, 5, 3, 9], 3) == [3, 5, 9]


def test_each_value_once():
    """Each value appears once in the result"""
    assert top([7, 7, 7, 8, 8, 9], 2) == [7, 8]


def test_negatives():
    """Negative values are counted the same way"""
    assert top([-1, -1, 2, 2, 3], 2) == [-1, 2]


def test_mostly_distinct():
    """50,000 distinct values, two of them repeated"""
    nums = list(range(50000)) + [42] * 3 + [7] * 2
    assert top(nums, 2) == [7, 42]
