def test_price_of():
    """The item's price, or None if it is not listed. Must not raise."""
    assert price_of({"tea": 2.5}, "tea") == 2.5
    assert price_of({"tea": 2.5}, "gold") == None


def test_stock_of():
    """The item's count, or 0 if it is not listed. Must not raise."""
    assert stock_of({"tea": 4}, "tea") == 4
    assert stock_of({"tea": 4}, "gold") == 0


def test_count_word():
    """In place: add 1 to word's count, starting from 0 if it has not been seen. No `if`."""
    args = [{"a": 2}, "a"]
    count_word(*args)
    assert args[0] == {"a": 3}
    args = [{"a": 2}, "b"]
    count_word(*args)
    assert args[0] == {"a": 2, "b": 1}
