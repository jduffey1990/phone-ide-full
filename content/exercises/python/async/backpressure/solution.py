import asyncio

DONE = object()


async def produce_consume(source, handle, size):
    queue = asyncio.Queue(maxsize=size)

    async def consume():
        while (item := await queue.get()) is not DONE:
            await handle(item)

    consumer = asyncio.create_task(consume())
    for item in source:
        await queue.put(item)
    await queue.put(DONE)
    await consumer
