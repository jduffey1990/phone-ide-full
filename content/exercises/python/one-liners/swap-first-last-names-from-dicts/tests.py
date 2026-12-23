def mutates_returns_none(fn, obj, expected):
    return fn(obj) is None and obj == expected

PEOPLE = [{"name": "Sarah", "age": 30}, {"name": "Bobby", "age": 40}, {"name": "Alice", "age": 40}]


def test_swap_first_last():
    """swap_first_last"""
    assert mutates_returns_none(swap_first_last, [1, 2, 3], [3, 2, 1])


def test_names_from_dicts():
    """names_from_dicts"""
    assert names_from_dicts(PEOPLE) == ["Sarah", "Bobby", "Alice"]
