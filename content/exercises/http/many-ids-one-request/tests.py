from urllib.parse import parse_qs, urlsplit


def ids_in(url):
    return parse_qs(urlsplit(url).query).get("id", [])


def server():
    """A fake server that, like the real one, filters posts by every id parameter it receives."""
    posts = [{"id": i, "title": f"post {i}"} for i in (1, 2, 3, 4)]
    urls = []

    async def fetch_json(url, **kwargs):
        urls.append(url)
        wanted = ids_in(url)
        return [p for p in posts if str(p["id"]) in wanted]

    return fetch_json, urls


async def test_one_parameter_per_id():
    """One request with one id parameter per id, in order"""
    fetch_json, urls = server()
    await posts_by_ids([3, 1], fetch_json)
    assert len(urls) == 1
    assert ids_in(urls[0]) == ["3", "1"]


async def test_matching_posts():
    """The matching posts come back"""
    fetch_json, _ = server()
    posts = await posts_by_ids([3, 1], fetch_json)
    assert sorted(p["id"] for p in posts) == [1, 3]


async def test_no_ids_no_request():
    """No ids means no request"""
    fetch_json, urls = server()
    assert await posts_by_ids([], fetch_json) == []
    assert urls == []
