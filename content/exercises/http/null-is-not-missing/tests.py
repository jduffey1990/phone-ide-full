def user(**extra):
    base = {"name": "Ada", "email": "ada@example.com"}
    base.update(extra)
    return base


def test_with_company():
    """A user with a company shows the company's name"""
    card = user_card(user(company={"name": "Initech", "catchPhrase": "x", "bs": "y"}))
    assert card == {"name": "Ada", "email": "ada@example.com", "company": "Initech"}


def test_company_null():
    """company: null shows "none" instead of crashing"""
    assert user_card(user(company=None))["company"] == "none"


def test_company_missing():
    """No company key at all also shows "none" """
    assert user_card(user())["company"] == "none"


def test_other_fields_without_company():
    """The other fields still come through when there is no company"""
    assert user_card(user(company=None)) == {"name": "Ada", "email": "ada@example.com", "company": "none"}
