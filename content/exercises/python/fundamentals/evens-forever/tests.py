import types


def is_gen(x):
    return isinstance(x, types.GeneratorType)


def test_evens_forever():
    """evens_forever"""
    assert is_gen(evens_forever()) and [next(g) for g in [evens_forever()] for _ in range(3)] == [0, 2, 4]
