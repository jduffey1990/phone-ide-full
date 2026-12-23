import asyncio


async def fetch_all(ids, fetch):
    return await asyncio.gather(*(fetch(i) for i in ids))
