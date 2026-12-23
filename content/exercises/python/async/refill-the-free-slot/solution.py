import asyncio


async def fetch_all(ids, fetch, limit):
    permits = asyncio.Semaphore(limit)

    async def one(item_id):
        async with permits:
            return await fetch(item_id)

    return await asyncio.gather(*(one(i) for i in ids))
