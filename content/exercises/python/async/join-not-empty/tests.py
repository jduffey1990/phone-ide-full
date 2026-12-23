import asyncio


def make_handle(steps=3):
    state = {"handled": []}

    async def handle(item):
        for _ in range(steps):
            await asyncio.sleep(0)
        state["handled"].append(item)

    return handle, state


async def test_all_handled():
    """Every item is handled by the time process_all returns"""
    handle, state = make_handle()
    await asyncio.wait_for(process_all(list(range(7)), handle, 3), 1)
    assert sorted(state["handled"]) == list(range(7))


async def test_one_worker():
    """With one worker the last item still finishes"""
    handle, state = make_handle()
    await asyncio.wait_for(process_all(["a", "b"], handle, 1), 1)
    assert state["handled"] == ["a", "b"]


async def test_nothing_to_do():
    """No items returns right away"""
    handle, state = make_handle()
    await asyncio.wait_for(process_all([], handle, 2), 1)
    assert state["handled"] == []
