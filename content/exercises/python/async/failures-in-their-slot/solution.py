import asyncio


async def fetch_report(ids, fetch):
    results = await asyncio.gather(*(fetch(i) for i in ids), return_exceptions=True)
    ok, failed = {}, {}
    for item_id, result in zip(ids, results):
        if isinstance(result, Exception):
            failed[item_id] = result
        else:
            ok[item_id] = result
    return ok, failed
