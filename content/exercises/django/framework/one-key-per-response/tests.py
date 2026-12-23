def test_param_order_ignored():
    """?a=1&b=2 and ?b=2&a=1 share a key"""
    assert cache_key("search", 7, {"a": "1", "b": "2"}) == cache_key("search", 7, {"b": "2", "a": "1"})


def test_safe_for_the_cache():
    """No spaces and at most 250 characters, even for long values"""
    key = cache_key("search", 7, {"q": "new york " * 50})
    assert (" " in key, len(key) <= 250) == (False, True)


def test_no_collision():
    """A value containing & cannot pose as a second parameter"""
    assert cache_key("search", 7, {"q": "x&sort=new"}) != cache_key("search", 7, {"q": "x", "sort": "new"})


def test_varies_on_user():
    """Two users never share an entry"""
    assert cache_key("search", 7, {"q": "x"}) != cache_key("search", 8, {"q": "x"})


def test_deterministic():
    """Equal inputs give equal keys"""
    assert cache_key("search", None, {"q": "x"}) == cache_key("search", None, {"q": "x"})
