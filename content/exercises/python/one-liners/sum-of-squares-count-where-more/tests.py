def test_sum_of_squares():
    """sum_of_squares"""
    assert sum_of_squares([1, 2, 3]) == 14


def test_count_where():
    """count_where"""
    assert count_where([1, 2, 3, 4], lambda x: x > 2) == 2


def test_strip_non_alnum():
    """strip_non_alnum"""
    assert strip_non_alnum("a-b c!") == "abc"
