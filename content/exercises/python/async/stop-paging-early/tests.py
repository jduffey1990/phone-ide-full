def make_pages(total, per_page):
    """A fake paged API with `total` items, `per_page` per page. Records pages asked for."""
    asked = []

    async def fetch_page(n):
        asked.append(n)
        start = (n - 1) * per_page
        return list(range(start, min(start + per_page, total)))

    return fetch_page, asked


async def take(source, n):
    out = []
    async for item in source:
        out.append(item)
        if len(out) == n:
            break
    return out


async def test_everything():
    """Iterating to the end yields every item"""
    fetch_page, asked = make_pages(5, 2)
    assert [x async for x in all_items(fetch_page)] == [0, 1, 2, 3, 4]
    assert asked == [1, 2, 3, 4]


async def test_stop_early():
    """Taking 3 items fetches only pages 1 and 2"""
    fetch_page, asked = make_pages(100, 2)
    assert await take(all_items(fetch_page), 3) == [0, 1, 2]
    assert asked == [1, 2]


async def test_first_item_first():
    """The first item arrives before page 2 is requested"""
    fetch_page, asked = make_pages(10, 2)
    source = all_items(fetch_page)
    assert await anext(source) == 0
    assert asked == [1]


async def test_empty():
    """No items, one request"""
    fetch_page, asked = make_pages(0, 2)
    assert [x async for x in all_items(fetch_page)] == []
    assert asked == [1]
