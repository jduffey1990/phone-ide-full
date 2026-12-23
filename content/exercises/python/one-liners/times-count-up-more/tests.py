import types


def is_gen(x):
    return isinstance(x, types.GeneratorType)


def test_times():
    """times"""
    assert times(5) == 10 and times(5, 3) == 15


def test_count_up():
    """count_up"""
    assert is_gen(count_up(3)) and list(count_up(3)) == [0, 1, 2]


def test_squares_gen():
    """squares_gen"""
    assert is_gen(squares_gen(3)) and list(squares_gen(3)) == [0, 1, 4]
