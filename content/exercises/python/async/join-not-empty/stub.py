import asyncio


async def process_all(items, handle, workers):
    queue = asyncio.Queue()
    for item in items:
        queue.put_nowait(item)

    async def worker():
        while True:
            item = await queue.get()
            await handle(item)

    tasks = [asyncio.create_task(worker()) for _ in range(workers)]
    while not queue.empty():
        await asyncio.sleep(0)
    for task in tasks:
        task.cancel()
