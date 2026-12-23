PATTERNS = [
    ("articles/<int:year>/", "archive"),
    ("articles/<slug:slug>/", "detail"),
    ("users/<str:username>/posts/", "user-posts"),
]


def test_int_is_an_int():
    """articles/2026/ gives year as the int 2026, not the string"""
    assert resolve(PATTERNS, "articles/2026/") == ("archive", {"year": 2026})


def test_slug():
    """articles/hello-world/ goes to the detail view"""
    assert resolve(PATTERNS, "articles/hello-world/") == ("detail", {"slug": "hello-world"})


def test_whole_path():
    """A route matches the whole path, not just its start"""
    assert resolve(PATTERNS, "articles/hello/comments/") == None


def test_str_segment():
    """str matches one segment"""
    assert resolve(PATTERNS, "users/ada/posts/") == ("user-posts", {"username": "ada"})


def test_no_match():
    """An unknown path gives None"""
    assert resolve(PATTERNS, "about/") == None
