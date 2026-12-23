import asyncio


def make_fetch(steps):
    """A fake fetch: mirror m answers after steps[m] loop turns and records whether it was cancelled."""
    state = {"cancelled": set(), "finished": set()}

    async def fetch(mirror):
        try:
            for _ in range(steps[mirror]):
                await asyncio.sleep(0)
        except asyncio.CancelledError:
            state["cancelled"].add(mirror)
            raise
        state["finished"].add(mirror)
        return f"file from {mirror}"

    return fetch, state


async def test_first_answer():
    """Returns the fastest mirror's answer"""
    fetch, _ = make_fetch({"eu": 5, "us": 1, "ap": 3})
    assert await fastest(["eu", "us", "ap"], fetch) == "file from us"


async def test_losers_stopped():
    """The slower requests are already cancelled when fastest returns"""
    fetch, state = make_fetch({"eu": 5, "us": 1, "ap": 3})
    await fastest(["eu", "us", "ap"], fetch)
    assert state["cancelled"] == {"eu", "ap"}


async def test_losers_never_finish():
    """No slow request runs to the end"""
    fetch, state = make_fetch({"eu": 5, "us": 1, "ap": 3})
    await fastest(["eu", "us", "ap"], fetch)
    for _ in range(10):
        await asyncio.sleep(0)
    assert state["finished"] == {"us"}


async def test_one_mirror():
    """A single mirror is simply awaited"""
    fetch, state = make_fetch({"eu": 2})
    assert await fastest(["eu"], fetch) == "file from eu"
    assert state["cancelled"] == set()
