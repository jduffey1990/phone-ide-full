def test_sums_per_key():
    assert tally([("a", 1), ("b", 2), ("a", 3)]) == {"a": 4, "b": 2}


def test_single_key():
    assert tally([("x", 5), ("x", 5)]) == {"x": 10}


def test_returns_plain_dict():
    assert type(tally([("a", 1)])) is dict


def test_empty():
    assert tally([]) == {}
