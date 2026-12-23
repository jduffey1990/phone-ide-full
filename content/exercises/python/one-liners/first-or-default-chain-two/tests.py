import types


def is_gen(x):
    return isinstance(x, types.GeneratorType)


def test_first_or_default():
    """first_or_default"""
    assert first_or_default([7, 8], 0) == 7 and first_or_default([], 0) == 0


def test_chain_two():
    """chain_two"""
    assert is_gen(chain_two([1], [2])) and list(chain_two([1], [2, 3])) == [1, 2, 3]
