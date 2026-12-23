import json


class FakeResponse:
    """What the HTTP function resolves with: ok, status, and a body that can be read only once."""

    def __init__(self, status, body_text):
        self.status = status
        self.ok = 200 <= status < 300
        self._body = body_text
        self._used = False

    def _read(self):
        if self._used:
            raise OSError("Response body is already used")
        self._used = True
        return self._body

    async def text(self):
        return self._read()

    async def json(self):
        return json.loads(self._read())


def server(status=201):
    """A fake server that, like the real one, reads the body only when Content-Type says JSON."""
    seen = []

    async def fetch(url, **init):
        headers = {name.lower(): value for name, value in (init.get("headers") or {}).items()}
        content_type = headers.get("content-type")
        body = init.get("body")
        seen.append({"url": url, "method": init.get("method"), "content_type": content_type, "body": body})
        parsed = {}
        if content_type is not None and "application/json" in content_type and isinstance(body, str):
            parsed = json.loads(body)
        return FakeResponse(status, json.dumps({**parsed, "id": 201}))

    return fetch, seen


TODO = {"title": "practice", "completed": False}


async def test_posts_to_todos():
    """POSTs to /todos"""
    fetch, seen = server()
    await create_todo(TODO, fetch)
    assert [seen[0]["method"], seen[0]["url"]] == ["POST", "https://jsonplaceholder.typicode.com/todos"]


async def test_body_is_json_text():
    """The body is the todo as JSON text"""
    fetch, seen = server()
    await create_todo(TODO, fetch)
    assert isinstance(seen[0]["body"], str), f"the body was sent as a {type(seen[0]['body']).__name__}"
    assert json.loads(seen[0]["body"]) == TODO


async def test_labeled_as_json():
    """The body is labeled as JSON"""
    fetch, seen = server()
    await create_todo(TODO, fetch)
    assert "application/json" in (seen[0]["content_type"] or "")


async def test_created_todo_comes_back():
    """The server reads the todo and sends it back as created"""
    fetch, _ = server()
    assert await create_todo(TODO, fetch) == {"title": "practice", "completed": False, "id": 201}


async def test_error_status():
    """An error status throws"""
    fetch, _ = server(500)
    try:
        await create_todo(TODO, fetch)
    except Exception as e:
        assert "500" in str(e)
        return
    assert False, "a 500 should raise"
