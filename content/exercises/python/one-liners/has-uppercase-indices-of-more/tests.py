def test_has_uppercase():
    """has_uppercase"""
    assert has_uppercase("abC") is True and has_uppercase("abc") is False


def test_indices_of():
    """indices_of"""
    assert indices_of([1, 2, 1], 1) == [0, 2]


def test_first_and_rest():
    """first_and_rest"""
    assert first_and_rest([1, 2, 3]) == (1, [2, 3])
