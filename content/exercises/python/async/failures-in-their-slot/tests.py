import asyncio


def make_fetch(bad=()):
    """A fake fetch: ids in bad raise ValueError after a loop turn. Tracks the peak in flight."""
    state = {"in_flight": 0, "peak": 0}

    async def fetch(item_id):
        state["in_flight"] += 1
        state["peak"] = max(state["peak"], state["in_flight"])
        await asyncio.sleep(0)
        state["in_flight"] -= 1
        if item_id in bad:
            raise ValueError(f"no item {item_id}")
        return f"item {item_id}"

    return fetch, state


async def test_all_ok():
    """With no failures everything is in ok"""
    fetch, _ = make_fetch()
    ok, failed = await fetch_report([1, 2], fetch)
    assert ok == {1: "item 1", 2: "item 2"}
    assert failed == {}


async def test_one_failure():
    """One failure does not lose the other results"""
    fetch, _ = make_fetch(bad={2})
    ok, failed = await fetch_report([1, 2, 3], fetch)
    assert ok == {1: "item 1", 3: "item 3"}
    assert list(failed) == [2]


async def test_failure_kept():
    """The failure is kept as the exception itself"""
    fetch, _ = make_fetch(bad={2})
    _, failed = await fetch_report([1, 2, 3], fetch)
    assert isinstance(failed[2], ValueError)
    assert str(failed[2]) == "no item 2"


async def test_all_at_once():
    """Every fetch runs at the same time"""
    fetch, state = make_fetch(bad={1, 3})
    await fetch_report([1, 2, 3, 4], fetch)
    assert state["peak"] == 4
