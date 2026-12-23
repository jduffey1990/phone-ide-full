def test_cheapest():
    assert cheapest([{"name": "a", "price": 5}, {"name": "b", "price": 3}]) == "b"


def test_tie_first_wins():
    out = cheapest([{"name": "a", "price": 3}, {"name": "b", "price": 3}])
    assert out == "a"


def test_empty_is_none():
    assert cheapest([]) is None
