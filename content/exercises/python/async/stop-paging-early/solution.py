async def all_items(fetch_page):
    page = 1
    while True:
        batch = await fetch_page(page)
        if not batch:
            return
        for item in batch:
            yield item
        page += 1
