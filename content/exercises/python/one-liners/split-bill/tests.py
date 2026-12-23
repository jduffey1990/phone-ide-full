from decimal import Decimal


def test_split_bill():
    """Each person's equal share as an exact decimal, cut off (never rounded up) at whole cents: """
    assert split_bill("100.00", 3) == Decimal("33.33")
    assert split_bill("20.00", 3) == Decimal("6.66")
    assert split_bill("10.00", 4) == Decimal("2.50")
    assert split_bill("0.05", 3) == Decimal("0.01")
