def mutates_returns_none(fn, obj, expected):
    return fn(obj) is None and obj == expected


def test_occurrences():
    """occurrences"""
    assert occurrences([1, 2, 1], 1) == 2


def test_sort_in_place():
    """sort_in_place"""
    assert mutates_returns_none(sort_in_place, [3, 1, 2], [1, 2, 3])


def test_sort_in_place_desc():
    """sort_in_place_desc"""
    assert mutates_returns_none(sort_in_place_desc, [3, 1, 2], [3, 2, 1])
