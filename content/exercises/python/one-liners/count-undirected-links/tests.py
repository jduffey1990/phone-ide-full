def test_reversed_pair():
    """A pair and its reverse count once"""
    assert distinct_links([("api", "db"), ("db", "api"), ("api", "cache")]) == 2


def test_all_distinct():
    """Different pairs each count"""
    assert distinct_links([("a", "b"), ("b", "c"), ("c", "a")]) == 3


def test_exact_repeat():
    """An exact repeat counts once"""
    assert distinct_links([("a", "b"), ("a", "b")]) == 1


def test_empty():
    """No links"""
    assert distinct_links([]) == 0
