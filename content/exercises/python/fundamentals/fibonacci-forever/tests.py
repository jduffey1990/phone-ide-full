def test_generator_start():
    """The generator yields 0, 1, 1, 2, 3, 5"""
    gen = fibonacci()
    assert [next(gen) for _ in range(6)] == [0, 1, 1, 2, 3, 5]


def test_first_eight():
    """first_n_fibs(8) matches the prompt"""
    assert first_n_fibs(8) == [0, 1, 1, 2, 3, 5, 8, 13]


def test_zero_and_one():
    """Zero gives an empty list and one gives just 0"""
    assert first_n_fibs(0) == []
    assert first_n_fibs(1) == [0]


def test_each_call_starts_fresh():
    """Two calls give the same answer, so no state is shared between generators"""
    assert first_n_fibs(5) == first_n_fibs(5) == [0, 1, 1, 2, 3]
