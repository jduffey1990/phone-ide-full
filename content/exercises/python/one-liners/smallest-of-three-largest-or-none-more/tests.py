def test_smallest_of_three():
    """smallest_of_three"""
    assert smallest_of_three(3, 1, 2) == 1


def test_largest_or_none():
    """largest_or_none"""
    assert largest_or_none([1, 3]) == 3 and largest_or_none([]) is None


def test_longest():
    """longest"""
    assert longest(["a", "ccc", "bb"]) == "ccc"
