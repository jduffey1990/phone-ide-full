def test_first_wins():
    """The earliest order is kept, not the latest"""
    orders = [{"id": 1, "customer": "ann"}, {"id": 2, "customer": "ann"}]
    assert first_orders(orders) == {"ann": 1}


def test_several_customers():
    """Each customer gets their own first order"""
    orders = [
        {"id": 10, "customer": "bo"},
        {"id": 11, "customer": "ann"},
        {"id": 12, "customer": "bo"},
        {"id": 13, "customer": "ann"},
    ]
    assert first_orders(orders) == {"bo": 10, "ann": 11}


def test_empty():
    """No orders, no customers"""
    assert first_orders([]) == {}
