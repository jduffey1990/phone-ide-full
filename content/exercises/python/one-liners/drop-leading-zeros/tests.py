def test_drop_leading_zeros():
    """Remove the zeros from the left end only: '0042' -> '42', '100' -> '100'."""
    assert drop_leading_zeros(["0042", "100", "7"]) == ["42", "100", "7"]
