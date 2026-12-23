def test_squares():
    """squares"""
    assert squares(4) == [0, 1, 4, 9]


def test_squares_of_evens():
    """squares_of_evens"""
    assert squares_of_evens([1, 2, 3, 4]) == [4, 16]


def test_parity_labels():
    """parity_labels"""
    assert parity_labels([1, 2]) == ["odd", "even"]
