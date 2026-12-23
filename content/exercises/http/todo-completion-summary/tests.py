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


def todos(*flags):
    return [{"id": i + 1, "completed": flag} for i, flag in enumerate(flags)]


async def test_summary():
    """Counts the completed todos and what is left"""
    fetch_json, _ = fake({"/todos": todos(True, False, True, False, False)})
    assert await todo_summary(fetch_json) == "there are 2 completed todos in a list of 5, leaving 3 to complete"


async def test_none_completed():
    """Nothing completed leaves everything"""
    fetch_json, _ = fake({"/todos": todos(False, False)})
    assert await todo_summary(fetch_json) == "there are 0 completed todos in a list of 2, leaving 2 to complete"


async def test_all_completed():
    """Everything completed leaves nothing"""
    fetch_json, _ = fake({"/todos": todos(True, True, True)})
    assert await todo_summary(fetch_json) == "there are 3 completed todos in a list of 3, leaving 0 to complete"


async def test_empty_list():
    """An empty list is zero of zero"""
    fetch_json, _ = fake({"/todos": []})
    assert await todo_summary(fetch_json) == "there are 0 completed todos in a list of 0, leaving 0 to complete"


async def test_one_request():
    """The todos come from one request to /todos"""
    fetch_json, calls = fake({"/todos": todos(True)})
    await todo_summary(fetch_json)
    assert calls == ["/todos"]
