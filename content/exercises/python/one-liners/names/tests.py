def test_names():
    """A list of just the names (the left-hand sides)."""
    assert names({"ann": 30, "bob": 25}) == ["ann", "bob"]
    assert names({}) == []
