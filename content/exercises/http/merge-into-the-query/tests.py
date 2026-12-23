def test_no_query_yet():
    """A URL without a query gets one"""
    assert with_params("https://api.test/posts", {"page": 2}) == "https://api.test/posts?page=2"


def test_existing_query():
    """An existing query is extended with &, not a second ?"""
    assert with_params("https://api.test/posts?q=tea", {"page": 2}) == "https://api.test/posts?q=tea&page=2"


def test_replaces_key():
    """A key already present takes the new value in its old place"""
    url = "https://api.test/posts?page=1&q=tea"
    assert with_params(url, {"page": 2}) == "https://api.test/posts?page=2&q=tea"


def test_fragment_stays_last():
    """The #fragment stays at the end"""
    url = "https://api.test/posts?q=tea#top"
    assert with_params(url, {"page": 2}) == "https://api.test/posts?q=tea&page=2#top"


def test_keeps_encoding():
    """Encoded values in the old query survive"""
    url = "https://api.test/search?q=tea+%26+cake"
    assert with_params(url, {"page": 2}) == "https://api.test/search?q=tea+%26+cake&page=2"


def test_keeps_blank_values():
    """A blank value like debug= is kept"""
    url = "https://api.test/posts?debug=&q=1"
    assert with_params(url, {"page": 2}) == "https://api.test/posts?debug=&q=1&page=2"
