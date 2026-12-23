from contextlib import aclosing


async def first_n(source, n):
    items = []
    async with aclosing(source):
        async for item in source:
            items.append(item)
            if len(items) == n:
                break
    return items
