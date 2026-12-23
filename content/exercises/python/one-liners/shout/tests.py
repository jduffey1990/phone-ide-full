def test_shout():
    """Make every word all caps."""
    assert shout(["hi", "Bob"]) == ["HI", "BOB"]
    assert shout([]) == []
