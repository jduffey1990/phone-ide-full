def test_dashes():
    """Ten digits with dashes"""
    assert normalize_phone("555-123-4567") == "+15551234567"


def test_parens_and_spaces():
    """Parentheses and spaces are dropped"""
    assert normalize_phone("(555) 123-4567") == "+15551234567"


def test_leading_country_code():
    """Eleven digits starting with 1 keep that 1"""
    assert normalize_phone("1-555-123-4567") == "+15551234567"


def test_eleven_digits_not_starting_with_one():
    """Eleven digits that do not start with 1 are not a US number"""
    assert normalize_phone("25551234567") == "25551234567"


def test_too_short_is_unchanged():
    """Too few digits returns the original string"""
    assert normalize_phone("12345") == "12345"
