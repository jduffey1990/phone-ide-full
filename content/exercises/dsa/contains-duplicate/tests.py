def test_repeat_far_apart():
    """A value repeated at the two ends is a duplicate"""
    assert contains_duplicate([1, 2, 3, 1]) == True


def test_all_distinct():
    """Distinct values have no duplicate"""
    assert contains_duplicate([1, 2, 3, 4]) == False


def test_empty():
    """An empty list has no duplicate"""
    assert contains_duplicate([]) == False


def test_single():
    """One number cannot repeat"""
    assert contains_duplicate([7]) == False


def test_adjacent_repeat():
    """Two equal neighbors are a duplicate"""
    assert contains_duplicate([5, 5]) == True


def test_zero_repeats():
    """A repeated 0 counts like any other value"""
    assert contains_duplicate([0, 4, 0]) == True


def test_sign_matters():
    """-1 and 1 are different values"""
    assert contains_duplicate([-1, 1]) == False


def test_long_distinct_list():
    """100,000 distinct numbers finish in time"""
    assert contains_duplicate(list(range(100000))) == False
