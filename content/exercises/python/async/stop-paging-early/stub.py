async def all_items(fetch_page):
    items = []
    page = 1
    while True:
        batch = await fetch_page(page)
        if not batch:
            break
        items.extend(batch)
        page += 1
    for item in items:
        yield item
