def test_pairs():
    """Plain pairs"""
    assert parse_query("a=1&b=2") == {"a": "1", "b": "2"}


def test_bare_flag():
    """A key without = gets an empty string"""
    assert parse_query("flag&x=1") == {"flag": "", "x": "1"}


def test_equals_in_value():
    """Only the first = separates key from value"""
    assert parse_query("token=x=y") == {"token": "x=y"}


def test_empty_pieces():
    """Empty pieces from doubled or trailing & are skipped"""
    assert parse_query("a=1&&b=2&") == {"a": "1", "b": "2"}


def test_empty():
    """An empty string gives an empty dict"""
    assert parse_query("") == {}
