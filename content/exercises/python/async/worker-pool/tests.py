import asyncio


def make_handle(steps=None):
    """A fake job handler: records the peak in flight and which task ran each job."""
    state = {"in_flight": 0, "peak": 0, "runners": set()}

    async def handle(job):
        state["runners"].add(id(asyncio.current_task()))
        state["in_flight"] += 1
        state["peak"] = max(state["peak"], state["in_flight"])
        for _ in range((steps or {}).get(job, 2)):
            await asyncio.sleep(0)
        state["in_flight"] -= 1
        return job.upper()

    return handle, state


async def test_results_in_order():
    """Results follow the order of jobs"""
    handle, _ = make_handle({"a": 5, "b": 1})
    assert list(await run_pool(["a", "b", "c", "d"], handle, 2)) == ["A", "B", "C", "D"]


async def test_workers_busy():
    """All workers run at the same time"""
    handle, state = make_handle()
    await run_pool(list("abcdef"), handle, 3)
    assert state["peak"] == 3


async def test_fixed_workers():
    """Exactly `workers` tasks handle the jobs, however many jobs there are"""
    handle, state = make_handle()
    await run_pool(list("abcdefghij"), handle, 3)
    assert len(state["runners"]) == 3


async def test_nothing_left_running():
    """No extra task is still alive after run_pool returns"""
    handle, _ = make_handle()
    before = len(asyncio.all_tasks())
    await run_pool(list("abcdef"), handle, 3)
    assert len(asyncio.all_tasks()) == before
