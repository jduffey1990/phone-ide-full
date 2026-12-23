import asyncio


def make_fetch(steps):
    """A fake fetch: item n takes steps[n] loop turns; records the peak number in flight."""
    state = {"in_flight": 0, "peak": 0}

    async def fetch(item_id):
        state["in_flight"] += 1
        state["peak"] = max(state["peak"], state["in_flight"])
        for _ in range(steps.get(item_id, 1)):
            await asyncio.sleep(0)
        state["in_flight"] -= 1
        return f"item {item_id}"

    return fetch, state


async def test_capped():
    """Never more than limit fetches at the same moment"""
    fetch, state = make_fetch({})
    await fetch_all(list(range(10)), fetch, 3)
    assert state["peak"] <= 3


async def test_still_concurrent():
    """Uses the whole limit, not one at a time"""
    fetch, state = make_fetch({})
    await fetch_all(list(range(10)), fetch, 3)
    assert state["peak"] == 3


async def test_order():
    """Results follow ids even when later ones finish first"""
    fetch, _ = make_fetch({0: 4, 1: 3, 2: 1, 3: 1})
    assert list(await fetch_all([0, 1, 2, 3], fetch, 2)) == ["item 0", "item 1", "item 2", "item 3"]


async def test_limit_above_count():
    """A limit larger than the batch is fine"""
    fetch, state = make_fetch({})
    assert list(await fetch_all([1, 2], fetch, 50)) == ["item 1", "item 2"]
    assert state["peak"] == 2
