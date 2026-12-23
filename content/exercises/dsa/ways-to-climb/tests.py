def test_small():
    """One to five steps: 1, 2, 3, 5, 8"""
    assert [count_steps(n) for n in range(1, 6)] == [1, 2, 3, 5, 8]


def test_zero():
    """No steps: one way, make no moves"""
    assert count_steps(0) == 1


def test_ten():
    """Ten steps"""
    assert count_steps(10) == 89


def test_past_32_bits():
    """Forty-five steps: the count no longer fits in 32 bits"""
    assert count_steps(45) == 1836311903


def test_large():
    """Seventy steps, instantly"""
    assert count_steps(70) == 308061521170129
