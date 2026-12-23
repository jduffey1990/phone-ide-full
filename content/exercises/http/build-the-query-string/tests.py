from urllib.parse import parse_qsl, urlsplit

BASE_URL = "https://api.test/search"


def read_back(url):
    """The (key, value) pairs a server would read from the URL, plus the URL before the ?."""
    assert isinstance(url, str), f"expected a URL string, got {url!r}"
    parts = urlsplit(url)
    assert parts.fragment == "", f"part of the URL became a #fragment: {url}"
    before_query = url.split("?")[0]
    return before_query, parse_qsl(parts.query, keep_blank_values=True)


def test_plain_values():
    """Each parameter becomes a key=value pair after the ?"""
    url = build_url(BASE_URL, {"q": "boat", "limit": 10})
    assert read_back(url) == (BASE_URL, [("q", "boat"), ("limit", "10")])


def test_space_and_ampersand():
    """A space and an & inside a value reach the server as part of that value"""
    url = build_url(BASE_URL, {"q": "salt & pepper", "limit": 10})
    assert read_back(url) == (BASE_URL, [("q", "salt & pepper"), ("limit", "10")])


def test_equals_and_hash():
    """An = and a # inside a value do not start a new pair or a fragment"""
    url = build_url(BASE_URL, {"q": "a=b #1"})
    assert read_back(url) == (BASE_URL, [("q", "a=b #1")])


def test_drops_null():
    """A null value is left out"""
    url = build_url(BASE_URL, {"q": "boat", "sort": None})
    assert read_back(url) == (BASE_URL, [("q", "boat")])


def test_keeps_zero():
    """0 is a real value and is sent"""
    assert build_url(BASE_URL, {"page": 0}) == BASE_URL + "?page=0"


def test_keeps_empty_string():
    """An empty string is a real value and is sent"""
    assert build_url(BASE_URL, {"q": ""}) == BASE_URL + "?q="


def test_all_null():
    """When every value is null the base comes back with no ?"""
    assert build_url(BASE_URL, {"sort": None}) == BASE_URL


def test_no_params():
    """No parameters, no ?"""
    assert build_url(BASE_URL, {}) == BASE_URL
