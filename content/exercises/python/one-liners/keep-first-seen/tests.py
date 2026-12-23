def test_first_seen_order():
    """Keeps the order items first appeared in"""
    assert keep_first_seen([3, 1, 3, 2, 1]) == [3, 1, 2]


def test_not_sorted():
    """Does not sort: a set would hand these back as 1, 2, 3"""
    assert keep_first_seen([3, 2, 1, 2, 3]) == [3, 2, 1]


def test_strings():
    """Works for any hashable item"""
    assert keep_first_seen(["b", "a", "b", "c", "a"]) == ["b", "a", "c"]


def test_empty():
    """An empty list stays empty"""
    assert keep_first_seen([]) == []


def test_new_list():
    """Returns a new list and leaves the input alone"""
    items = [1, 1, 2]
    result = keep_first_seen(items)
    assert items == [1, 1, 2]
    assert result is not items
