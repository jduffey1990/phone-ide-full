def test_reverse_string():
    """reverse_string"""
    assert reverse_string("abc") == "cba"


def test_first_n():
    """first_n"""
    assert first_n([1, 2, 3, 4], 2) == [1, 2]


def test_last_n():
    """last_n"""
    assert last_n([1, 2, 3, 4], 2) == [3, 4]
