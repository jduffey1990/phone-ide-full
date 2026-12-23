class FakeServer:
    """Serves one resource at "/a" with a version tag, and 404 elsewhere. Records the If-None-Match values it saw."""

    def __init__(self, body, etag='"v1"', name="ETag"):
        self.body = body
        self.etag = etag
        self.name = name
        self.seen = []

    async def send(self, url, headers):
        sent = headers.get("If-None-Match")
        self.seen.append(sent)
        if url != "/a":
            return Response(404, {}, {"error": "not found"})
        if self.etag is not None and sent == self.etag:
            return Response(304, {self.name: self.etag}, None)
        extra = {self.name: self.etag} if self.etag is not None else {}
        return Response(200, extra, self.body)


async def test_first_fetch():
    """The first request has no If-None-Match and returns the body"""
    server = FakeServer({"title": "first"})
    cache = EtagCache(server.send)
    assert await cache.get("/a") == {"title": "first"}
    assert server.seen == [None]


async def test_sends_etag_back():
    """The second request sends the stored ETag as If-None-Match"""
    server = FakeServer({"title": "first"})
    cache = EtagCache(server.send)
    await cache.get("/a")
    await cache.get("/a")
    assert server.seen == [None, '"v1"']


async def test_not_modified_returns_stored():
    """A 304 returns the stored body"""
    server = FakeServer({"title": "first"})
    cache = EtagCache(server.send)
    await cache.get("/a")
    assert await cache.get("/a") == {"title": "first"}


async def test_changed():
    """A changed resource comes back new, and its ETag replaces the stored one"""
    server = FakeServer({"title": "first"})
    cache = EtagCache(server.send)
    await cache.get("/a")
    server.body, server.etag = {"title": "second"}, '"v2"'
    assert await cache.get("/a") == {"title": "second"}
    assert await cache.get("/a") == {"title": "second"}
    assert server.seen == [None, '"v1"', '"v2"']


async def test_lowercase_header():
    """An etag header in lowercase is still used"""
    server = FakeServer({"title": "first"}, name="etag")
    cache = EtagCache(server.send)
    await cache.get("/a")
    await cache.get("/a")
    assert server.seen == [None, '"v1"']


async def test_no_etag():
    """A response without an ETag is not stored"""
    server = FakeServer({"title": "first"}, etag=None)
    cache = EtagCache(server.send)
    await cache.get("/a")
    assert await cache.get("/a") == {"title": "first"}
    assert server.seen == [None, None]


async def test_error_status():
    """A 404 still fails, with the status in the message"""
    server = FakeServer({"title": "first"})
    cache = EtagCache(server.send)
    try:
        await cache.get("/missing")
    except Exception as e:
        assert "404" in str(e), f"the error message should contain 404, got: {e!r}"
        return
    assert False, "a 404 should raise, not return a body"
