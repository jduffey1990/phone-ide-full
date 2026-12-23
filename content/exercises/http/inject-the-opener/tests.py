import json


class FakeResponse:
    """Stands in for what urlopen returns: a context manager whose read() gives the body as bytes."""

    def __init__(self, body_bytes):
        self._body = body_bytes
        self.closed = False

    def read(self):
        return self._body

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.closed = True
        return False


def make_opener(payload, record=None):
    """A fake urlopen that answers with `payload` as a JSON body and records the URLs it is given."""
    response = FakeResponse(json.dumps(payload, ensure_ascii=False).encode("utf-8"))

    def fake_urlopen(url):
        if record is not None:
            record.append(url)
        return response

    fake_urlopen.response = response
    return fake_urlopen


def test_object_becomes_dict():
    """A JSON object comes back as a mapping"""
    opener = make_opener({"id": 1, "name": "ada"})
    assert get_json("http://x", urlopen=opener) == {"id": 1, "name": "ada"}


def test_array_becomes_list():
    """A JSON array comes back as a list"""
    opener = make_opener([1, 2, 3])
    assert get_json("http://x", urlopen=opener) == [1, 2, 3]


def test_non_ascii_body():
    """Non-ASCII text in the body survives"""
    opener = make_opener({"name": "zo\u00eb"})
    assert get_json("http://x", urlopen=opener) == {"name": "zo\u00eb"}


def test_url_reaches_the_opener():
    """The URL is passed to the injected function, once"""
    seen = []
    opener = make_opener({"ok": True}, record=seen)
    get_json("http://example.com/data", urlopen=opener)
    assert seen == ["http://example.com/data"]


def test_closes_the_response():
    """The response is finished with by the time the function returns"""
    opener = make_opener({"ok": True})
    get_json("http://x", urlopen=opener)
    assert opener.response.closed is True
