import asyncio


async def fetch_all(ids, fetch, limit):
    results = []
    for start in range(0, len(ids), limit):
        chunk = ids[start:start + limit]
        results += await asyncio.gather(*(fetch(i) for i in chunk))
    return results
