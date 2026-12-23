def test_count_in_range():
    """nums is sorted. How many elements satisfy lo <= element <= hi, from two O(log n) lookups. """
    assert count_in_range([1, 2, 2, 3, 5], 2, 3) == 3
    assert count_in_range([1, 2, 2, 3, 5], 0, 9) == 5
    assert count_in_range([1, 5], 2, 4) == 0
    assert count_in_range([], 0, 9) == 0


def test_in_sorted():
    """nums is sorted. True if x is in it, in O(log n). Must not raise when x is bigger than ever"""
    assert in_sorted([1, 3, 5], 3) == True
    assert in_sorted([1, 3, 5], 4) == False
    assert in_sorted([1, 3, 5], 9) == False
    assert in_sorted([1, 3, 5], 0) == False
    assert in_sorted([], 1) == False
