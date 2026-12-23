def test_overlapping():
    """Overlapping subarrays count separately"""
    assert subarray_sum([1, 1, 1], 2) == 2


def test_different_lengths():
    """Subarrays of different lengths can both match: [1, 2] and [3]"""
    assert subarray_sum([1, 2, 3], 3) == 2


def test_starts_at_index_zero():
    """A subarray that starts at index 0 counts"""
    assert subarray_sum([3], 3) == 1


def test_zero_extends_a_match():
    """A zero after a match makes one more subarray"""
    assert subarray_sum([1, -1, 0], 0) == 3


def test_repeated_totals():
    """A running total seen several times counts once per occurrence"""
    assert subarray_sum([0, 0, 0], 0) == 6


def test_negatives():
    """Negative numbers bring the running total back to an earlier value"""
    assert subarray_sum([3, 4, 7, 2, -3, 1, 4, 2], 7) == 4


def test_empty_subarray_is_not_counted():
    """With k = 0 the empty subarray is not counted"""
    assert subarray_sum([1, 2, 3], 0) == 0


def test_no_match():
    """No subarray matches"""
    assert subarray_sum([1, 2, 3], 7) == 0


def test_empty_list():
    """An empty list has no subarrays"""
    assert subarray_sum([], 0) == 0


def test_long_list():
    """50,000 ones have 49,999 pairs"""
    assert subarray_sum([1] * 50000, 2) == 49999
