def test_paired():
    """Match the two lists up position by position: (['ann'], [30]) -> [('ann', 30)]."""
    assert paired(["ann", "bob"], [30, 25]) == [("ann", 30), ("bob", 25)]


def test_lookup_table():
    """A dict from the two lists matched up position by position."""
    assert lookup_table(["a", "b"], [1, 2]) == {"a": 1, "b": 2}
