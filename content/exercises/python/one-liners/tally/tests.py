def test_tally():
    """Number of times value appears."""
    assert tally([1, 2, 1, 1], 1) == 3
    assert tally([1, 2], 9) == 0
