API = "https://jsonplaceholder.typicode.com"


def fake(routes):
    """A fake fetch_json: routes maps a path to its JSON. Records every path asked for."""
    calls = []

    async def fetch_json(url, **kwargs):
        assert url.startswith(API), f"unexpected URL {url}"
        path = url[len(API):]
        calls.append(path)
        assert path in routes, f"unexpected request for {path}"
        return routes[path]

    return fetch_json, calls


async def test_numbered_from_one():
    """Posts are numbered from 1, not by their own id"""
    fetch_json, _ = fake({"/posts?userId=5": [
        {"id": 41, "userId": 5, "title": "alpha"},
        {"id": 42, "userId": 5, "title": "beta"},
    ]})
    assert await numbered_post_titles(fetch_json, 5) == [
        "The title for user 5's post 1 is alpha",
        "The title for user 5's post 2 is beta",
    ]


async def test_filter_in_the_url():
    """The only request is /posts?userId=9, so the server does the filtering"""
    fetch_json, calls = fake({"/posts?userId=9": [{"id": 81, "userId": 9, "title": "gamma"}]})
    assert await numbered_post_titles(fetch_json, 9) == ["The title for user 9's post 1 is gamma"]
    assert calls == ["/posts?userId=9"]


async def test_no_posts():
    """A user with no posts gives no lines"""
    fetch_json, _ = fake({"/posts?userId=3": []})
    assert await numbered_post_titles(fetch_json, 3) == []
