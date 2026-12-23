def test_greedy_is_wrong():
    """3 + 3 beats the greedy 4 + 1 + 1"""
    assert fewest_coins([1, 3, 4], 6) == 2


def test_odd_from_even():
    """An odd amount cannot be made from even coins"""
    assert fewest_coins([2], 3) == -1


def test_smaller_than_every_coin():
    """An amount smaller than every coin cannot be made"""
    assert fewest_coins([5, 10], 3) == -1


def test_zero():
    """Zero needs no coins"""
    assert fewest_coins([1, 2], 0) == 0


def test_usual():
    """Ordinary coins: 25 + 25 + 10 + 1 + 1 + 1"""
    assert fewest_coins([1, 5, 10, 25], 63) == 6


def test_larger():
    """A bigger amount with awkward coins"""
    assert fewest_coins([186, 419, 83, 408], 6249) == 20
