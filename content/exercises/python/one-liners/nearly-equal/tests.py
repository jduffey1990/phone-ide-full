def test_nearly_equal():
    """True if the two floats are equal apart from rounding error: 0.1 + 0.2 and 0.3 count as equ"""
    assert nearly_equal(0.1 + 0.2, 0.3) == True
    assert nearly_equal(1e20 + 1e5, 1e20) == True
    assert nearly_equal(1.0, 1.1) == False
    assert nearly_equal(1.0, 1.0001) == False
