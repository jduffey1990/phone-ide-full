def test_plain():
    """A plain id is unchanged"""
    assert user_url("7") == "https://jsonplaceholder.typicode.com/users/7"


def test_slash():
    """A slash is encoded, so it cannot add a path level"""
    assert user_url("a/b") == "https://jsonplaceholder.typicode.com/users/a%2Fb"


def test_dot_dot():
    """../ cannot climb out of /users"""
    assert user_url("../posts") == "https://jsonplaceholder.typicode.com/users/..%2Fposts"


def test_space_is_percent_20():
    """A space in a path is %20, not +"""
    assert user_url("a b") == "https://jsonplaceholder.typicode.com/users/a%20b"


def test_query_chars():
    """? and # are encoded instead of starting a query or fragment"""
    assert user_url("x?admin=1#y") == "https://jsonplaceholder.typicode.com/users/x%3Fadmin%3D1%23y"


def test_unicode():
    """Non-ASCII text is UTF-8, percent-encoded"""
    assert user_url("zo\u00eb") == "https://jsonplaceholder.typicode.com/users/zo%C3%AB"
