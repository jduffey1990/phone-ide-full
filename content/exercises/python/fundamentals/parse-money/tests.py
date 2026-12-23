def test_dollar_sign_and_commas():
    """'$1,234.56' becomes 1234.56"""
    assert parse_money("$1,234.56") == 1234.56


def test_plain_string_and_spaces():
    """A plain numeric string, even padded, parses"""
    assert parse_money(" 42.50 ") == 42.5


def test_numbers_become_floats():
    """An int comes back as a float"""
    result = parse_money(7)
    assert result == 7.0 and isinstance(result, float)


def test_garbage_is_none():
    """Text that is not a number returns None"""
    assert parse_money("twelve dollars") is None


def test_none_is_none():
    """None returns None instead of raising"""
    assert parse_money(None) is None
