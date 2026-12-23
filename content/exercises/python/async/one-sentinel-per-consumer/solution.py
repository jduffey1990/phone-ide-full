import asyncio

DONE = object()


async def pipeline(source, handle, consumers):
    queue = asyncio.Queue()

    async def consume():
        while True:
            item = await queue.get()
            if item is DONE:
                return
            await handle(item)

    tasks = [asyncio.create_task(consume()) for _ in range(consumers)]
    async for item in source:
        await queue.put(item)
    for _ in tasks:
        await queue.put(DONE)
    await asyncio.gather(*tasks)
