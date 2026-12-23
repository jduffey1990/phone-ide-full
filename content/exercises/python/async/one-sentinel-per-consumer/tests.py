import asyncio


async def slow_source(items):
    """Items arrive one loop turn apart, like a stream."""
    for item in items:
        await asyncio.sleep(0)
        yield item


def make_handle():
    state = {"handled": [], "in_flight": 0, "peak": 0}

    async def handle(item):
        state["in_flight"] += 1
        state["peak"] = max(state["peak"], state["in_flight"])
        await asyncio.sleep(0)
        await asyncio.sleep(0)
        state["in_flight"] -= 1
        state["handled"].append(item)

    return handle, state


async def finishes(coro):
    try:
        await asyncio.wait_for(coro, 1)
    except TimeoutError:
        assert False, "pipeline never returned: a consumer is still waiting on the queue"


async def test_one_consumer():
    """One consumer handles everything and pipeline returns"""
    handle, state = make_handle()
    await finishes(pipeline(slow_source(range(5)), handle, 1))
    assert state["handled"] == [0, 1, 2, 3, 4]


async def test_three_consumers():
    """Three consumers: pipeline still returns"""
    handle, state = make_handle()
    await finishes(pipeline(slow_source(range(9)), handle, 3))
    assert sorted(state["handled"]) == list(range(9))


async def test_consumers_overlap():
    """The consumers really work in parallel"""
    handle, state = make_handle()
    await finishes(pipeline(slow_source(range(9)), handle, 3))
    assert state["peak"] > 1


async def test_no_items():
    """An empty source shuts down cleanly"""
    handle, state = make_handle()
    await finishes(pipeline(slow_source([]), handle, 4))
    assert state["handled"] == []
