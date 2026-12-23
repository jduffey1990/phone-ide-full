import asyncio


def make_load(fail=False):
    calls = []

    async def load(key):
        calls.append(key)
        await asyncio.sleep(0)
        await asyncio.sleep(0)
        if fail:
            raise LookupError(f"db down for {key}")
        return f"value of {key}"

    return load, calls


async def test_one_caller():
    """A single get loads the value"""
    load, calls = make_load()
    assert await Loader(load).get("a") == "value of a"
    assert calls == ["a"]


async def test_shared():
    """Five concurrent gets for one key make one load and all get the value"""
    load, calls = make_load()
    loader = Loader(load)
    results = await asyncio.gather(*(loader.get("a") for _ in range(5)))
    assert list(results) == ["value of a"] * 5
    assert calls == ["a"]


async def test_keys_separate():
    """Different keys load separately"""
    load, calls = make_load()
    loader = Loader(load)
    await asyncio.gather(loader.get("a"), loader.get("b"), loader.get("a"))
    assert sorted(calls) == ["a", "b"]


async def test_not_a_cache():
    """After a load finishes, the next get loads again"""
    load, calls = make_load()
    loader = Loader(load)
    await loader.get("a")
    await loader.get("a")
    assert calls == ["a", "a"]


async def test_error_shared_then_retried():
    """Every waiter sees the error, and the next get tries again"""
    load, calls = make_load(fail=True)
    loader = Loader(load)
    results = await asyncio.gather(loader.get("a"), loader.get("a"), return_exceptions=True)
    assert [type(r).__name__ for r in results] == ["LookupError", "LookupError"]
    await asyncio.gather(loader.get("a"), return_exceptions=True)
    assert calls == ["a", "a"]
