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


async def test_one_line_per_user():
    """Each user becomes one line, in the order the API sends them"""
    fetch_json, _ = fake({"/users": [
        {"id": 1, "name": "Leanne Graham", "email": "Sincere@april.biz"},
        {"id": 2, "name": "Ervin Howell", "email": "Shanna@melissa.tv"},
    ]})
    assert await user_contact_lines(fetch_json) == [
        "user Leanne Graham has an email of Sincere@april.biz",
        "user Ervin Howell has an email of Shanna@melissa.tv",
    ]


async def test_one_request():
    """The users come from one request to /users"""
    fetch_json, calls = fake({"/users": [{"id": 1, "name": "A", "email": "a@x.io"}]})
    await user_contact_lines(fetch_json)
    assert calls == ["/users"]


async def test_no_users():
    """No users gives no lines"""
    fetch_json, _ = fake({"/users": []})
    assert await user_contact_lines(fetch_json) == []
