import asyncio


def make_fetch(bad=(), hang=()):
    """A fake fetch: ids in bad raise ValueError after a turn; ids in hang never answer and record a cancel."""
    state = {"cancelled": set()}

    async def fetch(item_id):
        await asyncio.sleep(0)
        if item_id in bad:
            raise ValueError(f"no item {item_id}")
        if item_id in hang:
            try:
                await asyncio.Event().wait()
            except asyncio.CancelledError:
                state["cancelled"].add(item_id)
                raise
        return f"item {item_id}"

    return fetch, state


def contains(error, kind):
    if isinstance(error, kind):
        return True
    return isinstance(error, BaseExceptionGroup) and any(contains(e, kind) for e in error.exceptions)


async def test_all_ok():
    """Every result, in order"""
    fetch, _ = make_fetch()
    assert list(await fetch_all([1, 2, 3], fetch)) == ["item 1", "item 2", "item 3"]


async def test_error_comes_out():
    """A failing fetch raises its ValueError"""
    fetch, _ = make_fetch(bad={2})
    try:
        await asyncio.wait_for(fetch_all([1, 2, 3], fetch), 1)
    except Exception as e:
        assert contains(e, ValueError)
        return
    assert False, "expected the ValueError to come out"


async def test_siblings_stopped():
    """The other fetches are cancelled before the error reaches the caller"""
    fetch, state = make_fetch(bad={2}, hang={1, 3})
    try:
        await asyncio.wait_for(fetch_all([1, 2, 3], fetch), 1)
    except Exception:
        pass
    assert state["cancelled"] == {1, 3}
