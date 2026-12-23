def test_right_align():
    """Left-pad each cell with spaces to width characters: ('7', 3) -> '  7'."""
    assert right_align(["7", "42", "1000"], 3) == ["  7", " 42", "1000"]
