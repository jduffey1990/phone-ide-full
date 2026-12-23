import asyncio


async def save(store, key, value):
    await asyncio.sleep(0)
    store[key] = value


async def save_all(store, items):
    for key, value in items:
        await save(store, key, value)
