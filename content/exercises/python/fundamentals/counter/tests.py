def test_top_by_count():
    out = top_tours(["kayak", "hike", "kayak", "bike", "hike", "kayak"], 2)
    assert out == [("kayak", 3), ("hike", 2)]


def test_ties_broken_alphabetically():
    out = top_tours(["hike", "bike"], 2)
    assert out == [("bike", 1), ("hike", 1)]


def test_n_larger_than_distinct():
    out = top_tours(["kayak", "kayak", "hike"], 99)
    assert out == [("kayak", 2), ("hike", 1)]


def test_n_zero_and_empty():
    assert top_tours(["kayak"], 0) == []
    assert top_tours([], 3) == []
