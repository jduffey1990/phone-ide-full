import asyncio


def fake(hops=0, error=None):
    """A fake fetch_json that answers after `hops` turns of the event loop. Records whether it was cancelled."""
    state = {"cancelled": False}

    async def fetch_json(url, **kwargs):
        try:
            for _ in range(hops):
                await asyncio.sleep(0)
        except asyncio.CancelledError:
            state["cancelled"] = True
            raise
        if error is not None:
            raise error
        return {"id": 1}

    return fetch_json, state


async def failure_message(awaitable):
    try:
        await awaitable
    except Exception as e:
        return str(e)
    return "no error"


async def test_fast_answer():
    """A fast answer comes through"""
    fetch_json, _ = fake()
    assert await get_with_timeout("/x", fetch_json, 5) == {"id": 1}


async def test_slow_answer_times_out():
    """A slow answer is reported as timed out"""
    fetch_json, _ = fake(hops=50)
    message = await failure_message(get_with_timeout("/x", fetch_json, 0))
    assert "timed out" in message


async def test_slow_request_cancelled():
    """Giving up cancels the request instead of leaving it running"""
    fetch_json, state = fake(hops=50)
    await failure_message(get_with_timeout("/x", fetch_json, 0))
    assert state["cancelled"] == True


async def test_other_failures_unchanged():
    """Other failures come through unchanged"""
    fetch_json, _ = fake(error=ConnectionError("network down"))
    assert await failure_message(get_with_timeout("/x", fetch_json, 5)) == "network down"


async def test_not_our_timeout():
    """A failure that only looks like ours keeps its own message"""
    fetch_json, _ = fake(error=TimeoutError("gave up upstream"))
    assert await failure_message(get_with_timeout("/x", fetch_json, 5)) == "gave up upstream"


async def test_nothing_fires_later():
    """Nothing fires after a fast answer"""
    fetch_json, state = fake()
    await get_with_timeout("/x", fetch_json, 5)
    for _ in range(3):
        await asyncio.sleep(0)
    assert state["cancelled"] == False
