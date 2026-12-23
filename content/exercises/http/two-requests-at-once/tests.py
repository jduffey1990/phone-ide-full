import asyncio

DATA = {
    "/posts": [
        {"userId": 1, "title": "first"},
        {"userId": 2, "title": "second"},
        {"userId": 9, "title": "orphan"},
    ],
    "/users": [
        {"id": 1, "name": "Leanne"},
        {"id": 2, "name": "Ervin"},
    ],
}


def fake_api():
    """A fake API that takes a few turns of the event loop per request. Tracks the peak in flight."""
    state = {"running": 0, "peak": 0}

    async def fetch_json(url, **kwargs):
        state["running"] += 1
        state["peak"] = max(state["peak"], state["running"])
        for _ in range(3):
            await asyncio.sleep(0)
        state["running"] -= 1
        return DATA[url.removeprefix("https://jsonplaceholder.typicode.com")]

    return fetch_json, state


async def test_overlap():
    """Both requests are in flight at the same time"""
    fetch_json, state = fake_api()
    await posts_with_authors(fetch_json)
    assert state["peak"] == 2


async def test_authors_joined():
    """Each post gets its author's name, in post order"""
    fetch_json, _ = fake_api()
    rows = await posts_with_authors(fetch_json)
    assert rows[:2] == [{"title": "first", "author": "Leanne"}, {"title": "second", "author": "Ervin"}]


async def test_unknown_author():
    """A post by a user who is not in the list still appears, as unknown"""
    fetch_json, _ = fake_api()
    rows = await posts_with_authors(fetch_json)
    assert rows[2] == {"title": "orphan", "author": "unknown"}
