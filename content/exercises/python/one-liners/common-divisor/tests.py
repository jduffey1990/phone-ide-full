def test_common_divisor():
    """The largest whole number that divides both: (12, 18) -> 6. No loop."""
    assert common_divisor(12, 18) == 6
    assert common_divisor(17, 5) == 1
    assert common_divisor(7, 0) == 7
    assert common_divisor(-4, 6) == 2
