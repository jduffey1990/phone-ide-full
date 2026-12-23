import asyncio


def make_fetch(behavior):
    """A fake price service: 'fast' answers at once, 'hang' never answers, 'broken' raises KeyError."""
    state = {"cancelled": False}

    async def fetch_price(item):
        await asyncio.sleep(0)
        if behavior == "broken":
            raise KeyError(item)
        if behavior == "hang":
            try:
                await asyncio.Event().wait()
            except asyncio.CancelledError:
                state["cancelled"] = True
                raise
        return 9.99

    return fetch_price, state


async def test_fast():
    """A quick answer is returned as is"""
    fetch, _ = make_fetch("fast")
    assert await price_or_default(fetch, "tea", 0.05, 0.0) == 9.99


async def test_slow():
    """A call that never answers gives the default"""
    fetch, _ = make_fetch("hang")
    assert await asyncio.wait_for(price_or_default(fetch, "tea", 0.02, 0.0), 1) == 0.0


async def test_slow_call_stopped():
    """The slow call is cancelled, not left running"""
    fetch, state = make_fetch("hang")
    await asyncio.wait_for(price_or_default(fetch, "tea", 0.02, 0.0), 1)
    assert state["cancelled"] is True


async def test_real_errors_raise():
    """Any other failure is not hidden behind the default"""
    fetch, _ = make_fetch("broken")
    try:
        await price_or_default(fetch, "tea", 0.05, 0.0)
    except KeyError:
        return
    assert False, "a KeyError from fetch_price should reach the caller"
