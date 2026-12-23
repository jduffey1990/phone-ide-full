def test_both_fields_reported():
    """A bad email and a bad username are reported together"""
    cleaned, errors = validate_signup({"email": "nope", "username": "x"})
    assert sorted(errors) == ["email", "username"]


def test_no_cleaned_data_on_errors():
    """Nothing comes back as cleaned while there are errors"""
    cleaned, errors = validate_signup({"email": "ada@example.com", "username": "x"})
    assert cleaned == {}


def test_only_bad_field_reported():
    """A good email is not reported when only the username is bad"""
    cleaned, errors = validate_signup({"email": "ada@example.com", "username": "x"})
    assert sorted(errors) == ["username"]


def test_messages_are_lists():
    """Each field maps to a list of messages"""
    cleaned, errors = validate_signup({"email": "nope", "username": "x"})
    assert all(isinstance(m, list) and m for m in errors.values()) == True


def test_clean_values_normalized():
    """Valid input comes back trimmed, email lowercased"""
    data = {"email": "  Ada@Example.COM ", "username": " ada ", "is_staff": True}
    assert validate_signup(data) == ({"email": "ada@example.com", "username": "ada"}, {})
