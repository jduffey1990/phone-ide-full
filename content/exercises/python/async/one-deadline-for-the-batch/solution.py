import asyncio


async def fetch_within(ids, fetch, seconds):
    tasks = {asyncio.create_task(fetch(i)): i for i in ids}
    if not tasks:
        return {}
    done, pending = await asyncio.wait(tasks, timeout=seconds)
    for task in pending:
        task.cancel()
    await asyncio.gather(*pending, return_exceptions=True)
    return {tasks[task]: task.result() for task in done}
