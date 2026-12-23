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


async def test_only_unfinished():
    """Completed todos are left out and the rest keep their order"""
    fetch_json, _ = fake({"/todos?userId=1": [
        {"id": 1, "title": "write", "completed": False},
        {"id": 2, "title": "read", "completed": True},
        {"id": 3, "title": "ship", "completed": False},
    ]})
    assert await incomplete_todo_titles(fetch_json, 1) == ["write", "ship"]


async def test_none_done():
    """Nothing completed returns every title"""
    fetch_json, _ = fake({"/todos?userId=5": [
        {"id": 1, "title": "b", "completed": False},
        {"id": 2, "title": "a", "completed": False},
    ]})
    assert await incomplete_todo_titles(fetch_json, 5) == ["b", "a"]


async def test_all_done():
    """Everything completed gives an empty list"""
    fetch_json, _ = fake({"/todos?userId=2": [{"id": 1, "title": "x", "completed": True}]})
    assert await incomplete_todo_titles(fetch_json, 2) == []


async def test_one_request():
    """The only request is for that user's todos"""
    fetch_json, calls = fake({"/todos?userId=7": []})
    await incomplete_todo_titles(fetch_json, 7)
    assert calls == ["/todos?userId=7"]
