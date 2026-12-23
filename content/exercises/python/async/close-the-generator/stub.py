async def first_n(source, n):
    items = []
    async for item in source:
        items.append(item)
        if len(items) == n:
            break
    return items
