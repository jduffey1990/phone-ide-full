def test_return_value_of_sort():
    """return_value_of_sort"""
    assert return_value_of_sort([2, 1]) is None


def test_return_value_of_append():
    """return_value_of_append"""
    assert return_value_of_append([], 1) is None


def test_n_zeros():
    """n_zeros"""
    assert n_zeros(3) == [0, 0, 0]
