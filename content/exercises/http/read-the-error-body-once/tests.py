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


def answer(status, body_text):
    """A fake fetch answering with a response whose body can be read only once."""

    async def fetch(url, **kwargs):
        return FakeResponse(status, body_text)

    return fetch


async def error_of(awaitable):
    """The message of the error this raises, or a note that it did not raise."""
    try:
        result = await awaitable
    except Exception as e:
        return str(e)
    return f"no error, returned {result!r}"


async def test_success():
    """A success returns the user"""
    assert await get_user(1, answer(200, '{"id":1,"name":"Leanne"}')) == {"id": 1, "name": "Leanne"}


async def test_json_error():
    """A JSON error uses the server's message"""
    assert await error_of(get_user(1, answer(403, '{"message":"not yours"}'))) == "not yours"


async def test_html_error():
    """An HTML error page gives HTTP <status>"""
    assert await error_of(get_user(1, answer(502, "<html>Bad Gateway</html>"))) == "HTTP 502"


async def test_json_without_message():
    """A JSON error without a message gives HTTP <status>"""
    assert await error_of(get_user(1, answer(404, "{}"))) == "HTTP 404"


async def test_empty_body():
    """An empty error body gives HTTP <status>"""
    assert await error_of(get_user(1, answer(500, ""))) == "HTTP 500"
