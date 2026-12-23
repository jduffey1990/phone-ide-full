import asyncio


async def tick(log, name):
    log.append(name)


async def ticker(log, name, times):
    for _ in range(times):
        await tick(log, name)
        await asyncio.sleep(0)
