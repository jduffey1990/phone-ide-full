import asyncio


def make_fetch(steps):
    """A fake fetch: item n takes steps[n] loop turns; logs starts and ends, tracks the peak."""
    state = {"log": [], "in_flight": 0, "peak": 0}

    async def fetch(item_id):
        state["log"].append(f"start {item_id}")
        state["in_flight"] += 1
        state["peak"] = max(state["peak"], state["in_flight"])
        for _ in range(steps.get(item_id, 1)):
            await asyncio.sleep(0)
        state["in_flight"] -= 1
        state["log"].append(f"end {item_id}")
        return f"item {item_id}"

    return fetch, state


async def test_slow_does_not_block_others():
    """Fetch 3 starts before slow fetch 1 is done"""
    fetch, state = make_fetch({1: 10})
    await fetch_all([1, 2, 3, 4], fetch, 2)
    log = state["log"]
    assert log.index("start 3") < log.index("end 1")


async def test_capped():
    """Still never more than limit at once"""
    fetch, state = make_fetch({1: 10, 5: 4})
    await fetch_all([1, 2, 3, 4, 5, 6], fetch, 2)
    assert state["peak"] == 2


async def test_order():
    """Results follow ids"""
    fetch, _ = make_fetch({1: 10})
    assert list(await fetch_all([1, 2, 3, 4], fetch, 2)) == ["item 1", "item 2", "item 3", "item 4"]
