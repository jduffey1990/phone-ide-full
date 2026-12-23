from decimal import Decimal


def test_exact_sum():
    """Add two amounts given as text and return the exact decimal result: '0.1' + '0.2' is exactl"""
    assert exact_sum("0.1", "0.2") == Decimal("0.3")
    assert exact_sum("1.10", "2.20") == Decimal("3.30")
    assert exact_sum("-0.1", "0.1") == Decimal("0")
