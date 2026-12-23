def test_total():
    """The sum of all the scores (the right-hand sides)."""
    assert total({"ann": 3, "bob": 4}) == 7
    assert total({}) == 0
