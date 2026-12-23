from types import SimpleNamespace


def req(method, data=None):
    return SimpleNamespace(method=method, data=data)


def test_get_still_lists():
    """GET still lists the articles"""
    r = article_view(req("GET"), ["intro"])
    assert (r.status, r.data) == (200, ["intro"])


def test_post_still_adds():
    """POST still adds an article"""
    articles = []
    r = article_view(req("POST", "new"), articles)
    assert (r.status, articles) == (201, ["new"])


def test_put_is_refused_with_405():
    """PUT is refused with 405 Method Not Allowed"""
    r = article_view(req("PUT", "x"), [])
    assert r.status == 405


def test_allow_header():
    """The refusal lists the methods that would work"""
    r = article_view(req("DELETE"), [])
    assert r.headers.get("Allow") == "GET, POST"


def test_refusal_changes_nothing():
    """A refused DELETE leaves the articles alone"""
    articles = ["intro"]
    article_view(req("DELETE"), articles)
    assert articles == ["intro"]
