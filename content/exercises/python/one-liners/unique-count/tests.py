def test_unique_count():
    """How many DIFFERENT values there are: [1, 1, 2] -> 2."""
    assert unique_count([1, 1, 2]) == 2
    assert unique_count([]) == 0
