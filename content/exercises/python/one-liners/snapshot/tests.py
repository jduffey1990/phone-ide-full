def test_snapshot():
    """Return a new dict with the same pairs. Changing it must not change d."""
    args = [{"a": 1}]
    got = snapshot(*args)
    assert got == {"a": 1}
    assert args[0] is not got
