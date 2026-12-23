def test_second_largest():
    """The 2nd largest of six numbers"""
    assert kth_largest([3, 2, 1, 5, 6, 4], 2) == 5


def test_duplicates_count():
    """Duplicates each take a place in the ranking"""
    assert kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4


def test_single_number():
    """One number, k is 1"""
    assert kth_largest([1], 1) == 1


def test_all_equal():
    """All equal values"""
    assert kth_largest([7, 7, 7], 2) == 7


def test_k_is_the_length():
    """K equal to the length gives the smallest"""
    assert kth_largest([2, 1], 2) == 1


def test_negatives():
    """The largest of negative numbers"""
    assert kth_largest([-1, -5, -3], 1) == -1


def test_largest_arrives_first():
    """The big values can arrive first"""
    assert kth_largest([9, 8, 7, 1, 2, 3], 3) == 7


def test_largest_arrives_last():
    """The big values can arrive last"""
    assert kth_largest([1, 2, 3, 7, 8, 9], 3) == 7


def test_long_list_small_k():
    """20,000 numbers, k is 3"""
    nums = [(i * 7919) % 20011 for i in range(20000)]
    assert kth_largest(nums, 3) == sorted(nums)[-3]
