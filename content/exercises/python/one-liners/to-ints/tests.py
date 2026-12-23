def test_to_ints():
    """Turn each numeric string into a whole number: ['1', '20'] -> [1, 20]."""
    assert to_ints(["1", "20", "-3"]) == [1, 20, -3]
