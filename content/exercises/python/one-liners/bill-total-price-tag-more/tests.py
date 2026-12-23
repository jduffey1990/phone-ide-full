from decimal import Decimal


def test_bill_total():
    """The exact decimal total of the price strings: three of '0.10' is exactly 0.30. An empty li"""
    assert bill_total(["0.10", "0.10", "0.10"]) == Decimal("0.30")
    assert bill_total(["19.99", "5.01"]) == Decimal("25.00")
    assert bill_total([]) == 0


def test_price_tag():
    """The amount as text with exactly two decimal places, rounded as an exact decimal: '12.5' ->"""
    assert price_tag("12.5") == "12.50"
    assert price_tag("2.675") == "2.68"
    assert price_tag("7") == "7.00"
    assert price_tag("0.999") == "1.00"


def test_clean_decimal():
    """The exact decimal that matches how the float prints: 0.1 -> exactly 0.1, not 0.10000000000"""
    assert clean_decimal(0.1) == Decimal("0.1")
    assert clean_decimal(2.675) == Decimal("2.675")
    assert clean_decimal(3.0) == Decimal("3")


def test_tax_due():
    """percent percent of price, exact and unrounded: ('19.99', '8.25') -> exactly 1.649175."""
    assert tax_due("19.99", "8.25") == Decimal("1.649175")
    assert tax_due("100", "7.5") == Decimal("7.5")
    assert tax_due("0.10", "0") == 0
