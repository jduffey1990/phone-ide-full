def test_how_many():
    """Number of times sub appears in text."""
    assert how_many("banana", "an") == 2
    assert how_many("banana", "x") == 0
