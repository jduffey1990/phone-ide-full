def test_two_decimals():
    """two_decimals"""
    assert two_decimals(3.14159) == "3.14"


def test_with_commas():
    """with_commas"""
    assert with_commas(1234567) == "1,234,567"


def test_as_percent():
    """as_percent"""
    assert as_percent(0.256) == "25.6%"
