def test_cleans_case_and_spaces():
    """Whitespace and capitals are removed from a valid address"""
    assert validate_email("  User@EXAMPLE.COM ") == "user@example.com"


def test_plus_tag_is_allowed():
    """A +tag in the local part is valid"""
    assert validate_email("a.b+tag@mail.example.org") == "a.b+tag@mail.example.org"


def test_missing_at_is_none():
    """No @ means None"""
    assert validate_email("not-an-email") is None


def test_missing_tld_is_none():
    """No top level domain means None"""
    assert validate_email("user@example") is None


def test_not_a_string_is_none():
    """A non-string returns None instead of raising"""
    assert validate_email(12345) is None
    assert validate_email(None) is None
