import asyncio


async def price_or_default(fetch_price, item, seconds, default):
    try:
        return await asyncio.wait_for(fetch_price(item), seconds)
    except TimeoutError:
        return default
