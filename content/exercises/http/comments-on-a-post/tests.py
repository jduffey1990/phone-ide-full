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


async def test_count_and_names():
    """Returns the count, then the names in the order the API sends them"""
    fetch_json, _ = fake({"/comments?postId=1": [
        {"id": 1, "postId": 1, "name": "second in the alphabet"},
        {"id": 2, "postId": 1, "name": "first in the alphabet"},
    ]})
    count, names = await comments_on_post(fetch_json, 1)
    assert count == 2
    assert names == ["second in the alphabet", "first in the alphabet"]


async def test_one_request():
    """Both answers come from a single request for that post"""
    fetch_json, calls = fake({"/comments?postId=4": [{"id": 9, "postId": 4, "name": "only"}]})
    await comments_on_post(fetch_json, 4)
    assert calls == ["/comments?postId=4"]


async def test_no_comments():
    """A post with no comments is zero and an empty list"""
    fetch_json, _ = fake({"/comments?postId=7": []})
    count, names = await comments_on_post(fetch_json, 7)
    assert count == 0
    assert names == []
