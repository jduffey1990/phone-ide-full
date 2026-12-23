import types


def test_example():
    """Flattens the example from the prompt"""
    assert list(flatten([1, [2, [3, 4], 5], 6])) == [1, 2, 3, 4, 5, 6]


def test_already_flat():
    """A flat list is unchanged"""
    assert list(flatten([1, 2, 3])) == [1, 2, 3]


def test_empty_sublists_vanish():
    """Empty lists at any depth contribute nothing"""
    assert list(flatten([[], [[]], 1, [[], 2]])) == [1, 2]


def test_strings_are_not_split():
    """A string is an item, not a list to descend into"""
    assert list(flatten(["ab", ["cd"]])) == ["ab", "cd"]


def test_is_a_generator():
    """It is lazy: a generator, not a finished list"""
    assert isinstance(flatten([1, [2]]), types.GeneratorType)
    assert next(flatten([7, [8]])) == 7
