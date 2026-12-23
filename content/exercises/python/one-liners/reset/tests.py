def test_reset():
    """In place: delete every pair."""
    args = [{"a": 1}]
    reset(*args)
    assert args[0] == {}
