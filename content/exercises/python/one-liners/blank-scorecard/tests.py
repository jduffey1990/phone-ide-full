def test_blank_scorecard():
    """A dict with every player as a key, all starting at 0. No comprehension."""
    assert blank_scorecard(["ann", "bob"]) == {"ann": 0, "bob": 0}
