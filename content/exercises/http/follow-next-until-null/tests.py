def fake_api(pages):
    """A fake API serving the given {url: page} map. Records the URLs asked for."""
    asked = []

    async def fetch_json(url, **kwargs):
        asked.append(url)
        assert url in pages, f"unexpected URL {url}"
        return pages[url]

    return fetch_json, asked


def page(names, next_url):
    return {"count": 99, "next": next_url, "results": [{"name": n, "url": "x"} for n in names]}


async def test_follows_next():
    """Follows next links until null"""
    fetch_json, asked = fake_api({
        "https://p.test/a": page(["ada", "bo"], "https://p.test/b"),
        "https://p.test/b": page(["cy"], None),
    })
    assert await all_names("https://p.test/a", fetch_json) == ["ada", "bo", "cy"]
    assert asked == ["https://p.test/a", "https://p.test/b"]


async def test_uses_url_as_given():
    """Uses the next URL exactly as the server sent it, opaque token and all"""
    fetch_json, _ = fake_api({
        "https://p.test/start": page(["a"], "https://p.test/start?cursor=Zx9_q"),
        "https://p.test/start?cursor=Zx9_q": page(["b"], None),
    })
    assert await all_names("https://p.test/start", fetch_json) == ["a", "b"]


async def test_empty_page_with_next():
    """An empty page that still has a next link is not the end"""
    fetch_json, _ = fake_api({
        "https://p.test/1": page(["a"], "https://p.test/2"),
        "https://p.test/2": page([], "https://p.test/3"),
        "https://p.test/3": page(["c"], None),
    })
    assert await all_names("https://p.test/1", fetch_json) == ["a", "c"]


async def test_single_page():
    """One page with next null is one request"""
    fetch_json, asked = fake_api({"https://p.test/1": page(["a"], None)})
    assert await all_names("https://p.test/1", fetch_json) == ["a"]
    assert len(asked) == 1
