def test_has_negative():
    """True if at least one number is below zero."""
    assert has_negative([1, -2, 3]) == True
    assert has_negative([1, 2]) == False
    assert has_negative([]) == False
