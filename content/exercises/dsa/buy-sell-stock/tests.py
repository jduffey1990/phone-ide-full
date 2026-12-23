def test_low_then_high():
    """Buys at the low and sells at the later high"""
    assert max_profit([7, 1, 5, 3, 6, 4]) == 5


def test_falling_market():
    """A falling market has no profit"""
    assert max_profit([7, 6, 4, 3, 1]) == 0


def test_buy_before_sell():
    """The sale comes after the purchase: the 1 is too late for the 4"""
    assert max_profit([2, 4, 1]) == 2


def test_new_low_after_the_high():
    """A new low after an early high is still used by later days"""
    assert max_profit([9, 1, 3]) == 2


def test_not_the_lowest_price():
    """The best trade need not buy at the lowest price"""
    assert max_profit([3, 8, 1, 4]) == 5


def test_flat_prices():
    """Flat prices make nothing"""
    assert max_profit([4, 4, 4]) == 0


def test_one_day():
    """One day cannot trade"""
    assert max_profit([5]) == 0


def test_no_days():
    """No days, no profit"""
    assert max_profit([]) == 0


def test_long_list():
    """100,000 rising days"""
    assert max_profit(list(range(100000))) == 99999
