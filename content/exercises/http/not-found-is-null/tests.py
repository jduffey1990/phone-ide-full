from phone_ide import FetchError


def fake(status, body=None):
    """A fake fetch_json that answers every URL with this status, recording the URLs."""
    calls = []

    async def fetch_json(url, **kwargs):
        calls.append(url)
        if status >= 400:
            raise FetchError(status, url)
        return body

    return fetch_json, calls


async def status_raised(status):
    fetch_json, _ = fake(status)
    try:
        result = await find_user(1, fetch_json)
    except FetchError as e:
        return e.status
    return f"no error, returned {result!r}"


async def test_right_url():
    """Asks for the right URL"""
    fetch_json, calls = fake(200, {"id": 3, "name": "Clementine"})
    await find_user(3, fetch_json)
    assert calls == ["https://jsonplaceholder.typicode.com/users/3"]


async def test_found():
    """A user that exists is returned"""
    fetch_json, _ = fake(200, {"id": 1, "name": "Leanne"})
    assert await find_user(1, fetch_json) == {"id": 1, "name": "Leanne"}


async def test_not_found():
    """A 404 means no such user: null"""
    fetch_json, _ = fake(404)
    assert await find_user(999, fetch_json) is None


async def test_server_error_raises():
    """A 500 is not 'no such user', it raises"""
    assert await status_raised(500) == 500


async def test_forbidden_raises():
    """A 403 raises too"""
    assert await status_raised(403) == 403
