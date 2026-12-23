import asyncio


async def fetch_report(ids, fetch):
    results = await asyncio.gather(*(fetch(i) for i in ids))
    return dict(zip(ids, results)), {}
