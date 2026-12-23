def test_combined_stock():
    """Add the two inventories item by item: {'tea': 2} and {'tea': 3, 'oil': 4} -> {'tea': 5, 'o"""
    assert combined_stock({"tea": 2, "jam": 1}, {"tea": 3, "oil": 4}) == {"tea": 5, "jam": 1, "oil": 4}
    assert combined_stock({}, {}) == {}


def test_remaining_stock():
    """Take sold away from stock item by item. Items that reach zero or below are left out entire"""
    assert remaining_stock({"tea": 5, "jam": 1}, {"tea": 2, "jam": 1}) == {"tea": 3}
    assert remaining_stock({"tea": 1}, {"tea": 4}) == {}
    assert remaining_stock({"tea": 1}, {"oil": 2}) == {"tea": 1}
