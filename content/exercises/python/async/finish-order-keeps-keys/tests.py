import asyncio


def make_fetch(steps):
    """A fake fetch: item n takes steps[n] turns of the event loop, and we record overlap."""
    state = {"in_flight": 0, "peak": 0}

    async def fetch(item_id):
        state["in_flight"] += 1
        state["peak"] = max(state["peak"], state["in_flight"])
        for _ in range(steps[item_id]):
            await asyncio.sleep(0)
        state["in_flight"] -= 1
        return f"item {item_id}"

    return fetch, state


async def test_finish_order():
    """Pairs come back fastest first"""
    fetch, _ = make_fetch({1: 2, 2: 3, 3: 1})
    result = await in_finish_order([1, 2, 3], fetch)
    assert result == [(3, "item 3"), (1, "item 1"), (2, "item 2")]


async def test_keys_match_results():
    """Each id is paired with its own result, not with its position in ids"""
    fetch, _ = make_fetch({10: 5, 20: 1, 30: 3})
    result = await in_finish_order([10, 20, 30], fetch)
    assert all(value == f"item {key}" for key, value in result)
    assert [key for key, _ in result] == [20, 30, 10]


async def test_all_at_once():
    """Every fetch is in flight at the same time"""
    fetch, state = make_fetch({1: 1, 2: 1, 3: 1, 4: 1})
    await in_finish_order([1, 2, 3, 4], fetch)
    assert state["peak"] == 4


async def test_empty():
    """No ids, no pairs"""
    fetch, _ = make_fetch({})
    assert await in_finish_order([], fetch) == []
