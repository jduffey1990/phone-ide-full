def test_first_above():
    """nums is sorted. Index of the first element > x, or len(nums) if there is none. O(log n), n"""
    assert first_above([1, 3, 3, 5], 3) == 3
    assert first_above([1, 3, 5], 4) == 2
    assert first_above([1, 3], 9) == 2
    assert first_above([1, 3], 0) == 0
    assert first_above([], 1) == 0
