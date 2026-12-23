import asyncio


def make_check(fail_on=()):
    """A fake check: every call takes one loop turn; calls whose number is in fail_on raise."""
    calls = {"n": 0}

    async def check():
        calls["n"] += 1
        await asyncio.sleep(0)
        if calls["n"] in fail_on:
            raise RuntimeError(f"check {calls['n']} failed")

    return check


async def test_keeps_polling_after_errors():
    """A failing check is logged and polling continues"""
    log = []
    task = asyncio.create_task(poll(make_check(fail_on={2}), log))
    for _ in range(5):
        await asyncio.sleep(0)
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        pass
    assert log == ["error: check 2 failed", "stopped"]


async def test_task_is_cancelled():
    """After cancel(), the task reports itself as cancelled"""
    log = []
    task = asyncio.create_task(poll(make_check(), log))
    await asyncio.sleep(0)
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        pass
    assert task.cancelled() is True


async def test_timeout_fires():
    """asyncio.timeout around poll raises TimeoutError"""
    log = []
    try:
        async with asyncio.timeout(0.01):
            await poll(make_check(), log)
    except TimeoutError:
        assert log == ["stopped"]
        return
    assert False, "the timeout never fired: poll returned normally"
