import re


def fake_api(total):
    """A fake /comments endpoint with `total` comments. Records the pages asked for."""
    pages = []

    async def fetch_json(url, **kwargs):
        match = re.fullmatch(r"https://jsonplaceholder\.typicode\.com/comments\?_page=(\d+)&_limit=(\d+)", url)
        assert match, f"unexpected URL {url}"
        page, limit = int(match[1]), int(match[2])
        pages.append(page)
        start = (page - 1) * limit
        return [{"id": i + 1} for i in range(start, min(start + limit, total))]

    return fetch_json, pages


async def test_everything():
    """Gets every comment, in order"""
    fetch_json, _ = fake_api(25)
    comments = await all_comments(fetch_json, per_page=10)
    assert [c["id"] for c in comments] == list(range(1, 26))


async def test_short_last_page():
    """25 comments at 10 per page is 3 requests, not 4"""
    fetch_json, pages = fake_api(25)
    await all_comments(fetch_json, per_page=10)
    assert pages == [1, 2, 3]


async def test_exact_multiple():
    """20 comments at 10 per page needs the empty third page to know it is done"""
    fetch_json, pages = fake_api(20)
    comments = await all_comments(fetch_json, per_page=10)
    assert len(comments) == 20
    assert pages == [1, 2, 3]


async def test_nothing():
    """No comments is one request"""
    fetch_json, pages = fake_api(0)
    assert await all_comments(fetch_json, per_page=10) == []
    assert pages == [1]
