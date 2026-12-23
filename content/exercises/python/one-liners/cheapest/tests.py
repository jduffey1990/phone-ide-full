def test_cheapest():
    """The k (name, price) pairs with the lowest price, lowest first. No sorting of the whole lis"""
    assert cheapest([("tea", 3), ("jam", 1), ("oil", 2)], 2) == [("jam", 1), ("oil", 2)]
    assert cheapest([("b", 1), ("a", 1), ("c", 0)], 2) == [("c", 0), ("b", 1)]
    assert cheapest([("tea", 3)], 5) == [("tea", 3)]
    assert cheapest([], 2) == []
