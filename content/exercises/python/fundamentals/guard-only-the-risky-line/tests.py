def make_take(stock):
    def take(sku, qty):
        if stock[sku] < qty:
            raise ValueError(f"only {stock[sku]} {sku} left")
        stock[sku] -= qty
        return stock[sku]
    return take


def test_reserves():
    """A good quantity reserves and returns what is left"""
    assert reserve(make_take({"mug": 5}), "mug", "2") == 3


def test_bad_input():
    """Unreadable quantity gives None"""
    assert reserve(make_take({"mug": 5}), "mug", "two") is None


def test_short_stock_propagates():
    """Running short is not bad input: the error reaches the caller"""
    try:
        reserve(make_take({"mug": 1}), "mug", "3")
        message = None
    except ValueError as e:
        message = str(e)
    assert message == "only 1 mug left"
