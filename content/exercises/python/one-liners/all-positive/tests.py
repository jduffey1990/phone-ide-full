def test_all_positive():
    """True only if every number is above zero."""
    assert all_positive([1, 2]) == True
    assert all_positive([1, 0]) == False
    assert all_positive([]) == True
