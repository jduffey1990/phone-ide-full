from decimal import Decimal


def test_round_cents():
    """The amount as an exact decimal with two places, ties going away from zero: '2.675' -> 2.68"""
    assert round_cents("2.675") == Decimal("2.68")
    assert round_cents("2.665") == Decimal("2.67")
    assert round_cents("1.005") == Decimal("1.01")
    assert round_cents("-2.675") == Decimal("-2.68")
    assert round_cents("3") == Decimal("3.00")
