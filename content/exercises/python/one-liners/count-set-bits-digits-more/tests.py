def test_count_set_bits():
    """count_set_bits"""
    assert count_set_bits(5) == 2


def test_digits():
    """digits"""
    assert digits(123) == [1, 2, 3]


def test_sign():
    """sign"""
    assert (sign(-3), sign(0), sign(7)) == (-1, 0, 1)
