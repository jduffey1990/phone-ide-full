def test_round_down():
    """The nearest int at or BELOW x, also for negatives: 2.5 -> 2, -2.5 -> -3."""
    assert round_down(2.5) == 2
    assert round_down(-2.5) == -3
    assert round_down(-3.0) == -3
    assert round_down(0.0) == 0
