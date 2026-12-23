def request(path, method="GET", timeout=10):
    return (path, method, timeout)


def test_default_applied():
    """The default fills in when not given"""
    get = with_defaults(request, timeout=30)
    assert get("/a") == ("/a", "GET", 30)


def test_call_time_wins():
    """A keyword at call time replaces the default"""
    get = with_defaults(request, timeout=30)
    assert get("/a", timeout=5) == ("/a", "GET", 5)


def test_override_does_not_stick():
    """An override applies to that call only"""
    get = with_defaults(request, timeout=30)
    get("/a", timeout=5)
    assert get("/b") == ("/b", "GET", 30)


def test_positional_through():
    """Positional arguments pass straight through"""
    post = with_defaults(request, timeout=1)
    assert post("/c", "POST") == ("/c", "POST", 1)
