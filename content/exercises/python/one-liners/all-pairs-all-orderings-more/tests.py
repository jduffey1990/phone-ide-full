def test_all_pairs():
    """all_pairs"""
    assert all_pairs([1, 2, 3]) == [(1, 2), (1, 3), (2, 3)]


def test_all_orderings():
    """all_orderings"""
    assert sorted(all_orderings([1, 2])) == [(1, 2), (2, 1)]


def test_cartesian():
    """cartesian"""
    assert cartesian([1, 2], "xy") == [(1, "x"), (1, "y"), (2, "x"), (2, "y")]
