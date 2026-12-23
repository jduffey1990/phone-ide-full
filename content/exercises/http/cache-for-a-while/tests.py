from phone_ide import FetchError


class Clock:
    def __init__(self):
        self.now = 100.0

    def __call__(self):
        return self.now


def fake(values):
    """A fake fetch_json: values maps url to a value, or to an int status of 400 or more to raise. Records calls."""
    calls = []

    async def fetch_json(url, **kwargs):
        calls.append(url)
        value = values[url]
        if isinstance(value, int) and value >= 400:
            raise FetchError(value, url)
        return value

    return fetch_json, calls


async def test_reuses_fresh():
    """A second get inside the lifetime does not fetch again"""
    fetch_json, calls = fake({"u": {"id": 1}})
    clock = Clock()
    cache = TtlCache(fetch_json, 60, clock)
    await cache.get("u")
    clock.now += 59.9
    assert await cache.get("u") == {"id": 1}
    assert calls == ["u"]


async def test_expires():
    """At exactly the lifetime the entry is stale and is fetched again"""
    fetch_json, calls = fake({"u": {"id": 1}})
    clock = Clock()
    cache = TtlCache(fetch_json, 60, clock)
    await cache.get("u")
    clock.now += 60
    await cache.get("u")
    assert calls == ["u", "u"]


async def test_refetch_restarts_the_lifetime():
    """A refetched entry is fresh for a full lifetime again"""
    fetch_json, calls = fake({"u": {"id": 1}})
    clock = Clock()
    cache = TtlCache(fetch_json, 60, clock)
    await cache.get("u")
    clock.now += 60
    await cache.get("u")
    clock.now += 59
    await cache.get("u")
    assert calls == ["u", "u"]


async def test_per_url():
    """Different URLs are cached separately"""
    fetch_json, calls = fake({"a": 1, "b": 2})
    cache = TtlCache(fetch_json, 60, Clock())
    assert [await cache.get("a"), await cache.get("b"), await cache.get("a")] == [1, 2, 1]
    assert calls == ["a", "b"]


async def test_empty_list_cached():
    """An empty list is a real answer and is cached"""
    fetch_json, calls = fake({"list": []})
    cache = TtlCache(fetch_json, 60, Clock())
    assert [await cache.get("list"), await cache.get("list")] == [[], []]
    assert calls == ["list"]


async def test_null_cached():
    """A null body is a real answer and is cached"""
    fetch_json, calls = fake({"none": None})
    cache = TtlCache(fetch_json, 60, Clock())
    assert [await cache.get("none"), await cache.get("none")] == [None, None]
    assert calls == ["none"]


async def test_failures_not_cached():
    """A failed fetch reaches the caller and is tried again next time"""
    fetch_json, calls = fake({"u": 503})
    cache = TtlCache(fetch_json, 60, Clock())
    failures = 0
    for _ in range(2):
        try:
            await cache.get("u")
        except FetchError:
            failures += 1
    assert failures == 2
    assert calls == ["u", "u"]
