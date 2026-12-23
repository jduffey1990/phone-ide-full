def test_minutes_and_seconds():
    """Whole minutes and leftover seconds, from one call: 125 -> (2, 5)."""
    assert minutes_and_seconds(125) == (2, 5)
    assert minutes_and_seconds(59) == (0, 59)
