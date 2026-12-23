def test_quiet_ones():
    """Keep the words whose letters are all lowercase."""
    assert quiet_ones(["hey", "Hey", "ok2", "NO"]) == ["hey", "ok2"]
