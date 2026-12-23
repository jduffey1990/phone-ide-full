from decimal import Decimal


def test_three_ways():
    """100.00 three ways"""
    assert split("100.00", 3) == [Decimal("33.34"), Decimal("33.33"), Decimal("33.33")]


def test_adds_up():
    """The shares always add back to the total"""
    assert sum(split("10.00", 6)) == Decimal("10.00")


def test_rounding_up_case():
    """When rounding would go up, the total still holds"""
    assert sum(split("0.05", 3)) == Decimal("0.05")


def test_whole_cents():
    """Every share is a whole number of cents"""
    assert all(s == s.quantize(Decimal("0.01")) for s in split("7.00", 3))


def test_even():
    """An even split has equal shares"""
    assert split("9.00", 3) == [Decimal("3"), Decimal("3"), Decimal("3")]
