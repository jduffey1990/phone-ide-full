def test_is_zip():
    """True or False: the WHOLE text is exactly five digits. '80226/n' and '802267' are not."""
    assert is_zip("80226") == True
    assert is_zip("8022") == False
    assert is_zip("802267") == False
    assert is_zip("80226\n") == False
    assert is_zip("a80226") == False
    assert is_zip("") == False
