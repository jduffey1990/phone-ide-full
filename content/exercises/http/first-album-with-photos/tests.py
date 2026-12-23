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


def routes():
    return {
        "/users?id=2": [{"id": 2, "name": "Ervin"}],
        "/albums?userId=2": [
            {"userId": 2, "id": 11, "title": "first"},
            {"userId": 2, "id": 12, "title": "second"},
        ],
        "/photos?albumId=11": [
            {"albumId": 11, "id": 101, "title": "p1", "url": "u1", "thumbnailUrl": "t1"},
            {"albumId": 11, "id": 102, "title": "p2", "url": "u2", "thumbnailUrl": "t2"},
        ],
        "/photos?albumId=12": [
            {"albumId": 12, "id": 201, "title": "other", "url": "u", "thumbnailUrl": "t"},
        ],
    }


async def test_photos_url_uses_the_album_id():
    """The photos request uses the id from the albums response, not the user id"""
    fetch_json, calls = fake(routes())
    await first_album_with_photos(fetch_json, 2)
    assert [c for c in calls if c.startswith("/photos")] == ["/photos?albumId=11"]


async def test_photos_wait_for_albums():
    """The photos request is sent after the albums response"""
    fetch_json, calls = fake(routes())
    await first_album_with_photos(fetch_json, 2)
    assert calls.index("/albums?userId=2") < calls.index("/photos?albumId=11")


async def test_first_album_is_returned():
    """The album returned is the first one, with its own fields"""
    fetch_json, _ = fake(routes())
    _, album = await first_album_with_photos(fetch_json, 2)
    assert (album["id"], album["title"]) == (11, "first")


async def test_photos_are_trimmed():
    """Each photo keeps id, title, url and thumbnailUrl only"""
    fetch_json, _ = fake(routes())
    _, album = await first_album_with_photos(fetch_json, 2)
    assert album["photos"] == [
        {"id": 101, "title": "p1", "url": "u1", "thumbnailUrl": "t1"},
        {"id": 102, "title": "p2", "url": "u2", "thumbnailUrl": "t2"},
    ]


async def test_users_are_passed_through():
    """The users list comes back as the API sent it"""
    fetch_json, _ = fake(routes())
    users, _ = await first_album_with_photos(fetch_json, 2)
    assert users == [{"id": 2, "name": "Ervin"}]


async def test_album_without_photos():
    """An album with no photos gets an empty list"""
    fetch_json, _ = fake({
        "/users?id=3": [{"id": 3, "name": "Clementine"}],
        "/albums?userId=3": [{"userId": 3, "id": 21, "title": "empty"}],
        "/photos?albumId=21": [],
    })
    _, album = await first_album_with_photos(fetch_json, 3)
    assert album.get("photos") == []
