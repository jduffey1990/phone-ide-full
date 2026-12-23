def test_adds_https():
    """A bare host gets https and loses the trailing slash"""
    assert normalize_url("example.com/path/") == "https://example.com/path"


def test_keeps_http():
    """An existing http scheme is kept"""
    assert normalize_url("http://example.com/") == "http://example.com"


def test_host_only():
    """A host alone has no path to keep"""
    assert normalize_url("example.com") == "https://example.com"


def test_query_and_fragment_dropped():
    """Query strings and fragments are not part of the result"""
    assert normalize_url("https://example.com/a/b/?x=1#top") == "https://example.com/a/b"
