import asyncio


def make_fetch(hang=()):
    """A fake fetch: ids in hang never answer, the rest answer after one loop turn."""
    state = {"cancelled": set()}

    async def fetch(item_id):
        await asyncio.sleep(0)
        if item_id in hang:
            try:
                await asyncio.Event().wait()
            except asyncio.CancelledError:
                state["cancelled"].add(item_id)
                raise
        return f"item {item_id}"

    return fetch, state


async def test_keeps_the_finished():
    """Finished fetches are in the result, slow ones are left out"""
    fetch, _ = make_fetch(hang={2})
    result = await asyncio.wait_for(fetch_within([1, 2, 3], fetch, 0.02), 1)
    assert result == {1: "item 1", 3: "item 3"}


async def test_stops_the_slow():
    """Fetches still running at the deadline are cancelled before it returns"""
    fetch, state = make_fetch(hang={2, 3})
    await asyncio.wait_for(fetch_within([1, 2, 3], fetch, 0.02), 1)
    assert state["cancelled"] == {2, 3}


async def test_does_not_wait_for_nothing():
    """When everything finishes early, it returns without waiting out the deadline"""
    fetch, _ = make_fetch()
    try:
        result = await asyncio.wait_for(fetch_within([1, 2], fetch, 30), 0.5)
    except TimeoutError:
        assert False, "everything was done, but fetch_within kept waiting for the deadline"
    assert result == {1: "item 1", 2: "item 2"}


async def test_empty():
    """No ids gives an empty dict"""
    fetch, _ = make_fetch()
    assert await asyncio.wait_for(fetch_within([], fetch, 0.02), 1) == {}
