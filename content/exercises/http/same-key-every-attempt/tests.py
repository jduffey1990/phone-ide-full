class FakeServer:
    """Creates orders, remembers idempotency keys, and can lose the response on chosen attempts."""

    def __init__(self, lose_response_on=()):
        self.created = []
        self.by_key = {}
        self.keys_seen = []
        self.lose = set(lose_response_on)
        self.attempt = 0

    async def post(self, url, body, headers):
        self.attempt += 1
        key = headers.get("Idempotency-Key")
        self.keys_seen.append(key)
        if key not in self.by_key:
            order = {**body, "id": len(self.created) + 1}
            self.created.append(order)
            self.by_key[key] = order
        if self.attempt in self.lose:
            raise TimeoutError("response lost")
        return self.by_key[key]


def key_maker():
    count = {"n": 0}

    def new_key():
        count["n"] += 1
        return f"key-{count['n']}"

    return new_key


async def test_happy_path():
    """One attempt creates one order and returns it"""
    server = FakeServer()
    order = await create_order({"title": "tea"}, server.post, key_maker())
    assert order == {"title": "tea", "id": 1}
    assert len(server.created) == 1


async def test_lost_response_creates_once():
    """When the first response is lost, the retry gets the same order back instead of a second one"""
    server = FakeServer(lose_response_on={1})
    order = await create_order({"title": "tea"}, server.post, key_maker())
    assert len(server.created) == 1
    assert order["id"] == 1


async def test_same_key_each_time():
    """Every attempt sends the same key"""
    server = FakeServer(lose_response_on={1, 2})
    await create_order({"title": "tea"}, server.post, key_maker())
    assert server.keys_seen == ["key-1", "key-1", "key-1"]


async def test_new_key_per_order():
    """A second order gets a key of its own"""
    server = FakeServer()
    new_key = key_maker()
    await create_order({"title": "tea"}, server.post, new_key)
    await create_order({"title": "tea"}, server.post, new_key)
    assert len(server.created) == 2


async def test_gives_up():
    """After the last attempt the timeout reaches the caller"""
    server = FakeServer(lose_response_on={1, 2, 3})
    try:
        await create_order({"title": "tea"}, server.post, key_maker())
    except TimeoutError:
        assert server.attempt == 3
        return
    assert False, "expected the timeout after 3 lost responses"
