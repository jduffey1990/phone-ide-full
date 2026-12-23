def test_first_at_least():
    """nums is sorted. Index of the first element >= x, or len(nums) if there is none. O(log n), """
    assert first_at_least([1, 3, 3, 5], 3) == 1
    assert first_at_least([1, 3, 5], 4) == 2
    assert first_at_least([1, 3], 9) == 2
    assert first_at_least([1, 3], 0) == 0
    assert first_at_least([], 1) == 0
