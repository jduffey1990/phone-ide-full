API = "https://jsonplaceholder.typicode.com"


def fake(routes):
    """A fake fetch_json: routes maps a path to its JSON. Records every path asked for."""
    calls = []

    async def fetch_json(url, **kwargs):
        assert url.startswith(API), f"unexpected URL {url}"
        path = url[len(API):]
        calls.append(path)
        assert path in routes, f"unexpected request for {path}"
        return routes[path]

    return fetch_json, calls


def album(size):
    return [{"id": i, "title": f"photo {i}"} for i in range(1, size + 1)]


async def test_first_five_of_many():
    """The titles are the first five, in order"""
    fetch_json, _ = fake({"/photos?albumId=3": album(50)})
    _, titles = await album_preview(fetch_json, 3)
    assert titles == ["photo 1", "photo 2", "photo 3", "photo 4", "photo 5"]


async def test_count_is_the_whole_album():
    """The count is the whole album, not the size of the preview"""
    fetch_json, _ = fake({"/photos?albumId=3": album(50)})
    count, _ = await album_preview(fetch_json, 3)
    assert count == 50


async def test_fewer_than_five():
    """A short album returns the titles it has"""
    fetch_json, _ = fake({"/photos?albumId=4": album(2)})
    count, titles = await album_preview(fetch_json, 4)
    assert count == 2
    assert titles == ["photo 1", "photo 2"]


async def test_empty_album():
    """An empty album is zero and no titles"""
    fetch_json, _ = fake({"/photos?albumId=6": []})
    count, titles = await album_preview(fetch_json, 6)
    assert count == 0
    assert titles == []


async def test_one_request():
    """Count and titles come from a single request for that album"""
    fetch_json, calls = fake({"/photos?albumId=8": album(6)})
    await album_preview(fetch_json, 8)
    assert calls == ["/photos?albumId=8"]
