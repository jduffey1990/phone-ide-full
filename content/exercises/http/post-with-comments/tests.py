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


def routes(post_id, comments):
    return {
        f"/posts/{post_id}": {"id": post_id, "userId": 4, "title": "t", "body": "b"},
        f"/posts/{post_id}/comments": comments,
    }


async def test_post_keeps_its_fields():
    """The post keeps every field it came with"""
    fetch_json, _ = fake(routes(1, []))
    post = await post_with_comments(fetch_json, 1)
    assert {k: v for k, v in post.items() if k != "comments"} == {"id": 1, "userId": 4, "title": "t", "body": "b"}


async def test_comments_keep_four_fields():
    """Each comment keeps id, name, email and body, in the order the API sends them"""
    fetch_json, _ = fake(routes(1, [
        {"id": 11, "name": "n2", "email": "e2", "body": "b2"},
        {"id": 10, "name": "n1", "email": "e1", "body": "b1"},
    ]))
    post = await post_with_comments(fetch_json, 1)
    assert post["comments"] == [
        {"id": 11, "name": "n2", "email": "e2", "body": "b2"},
        {"id": 10, "name": "n1", "email": "e1", "body": "b1"},
    ]


async def test_post_id_is_dropped():
    """The postId on a comment is dropped"""
    fetch_json, _ = fake(routes(1, [{"postId": 1, "id": 10, "name": "n", "email": "e", "body": "b"}]))
    post = await post_with_comments(fetch_json, 1)
    assert post["comments"] == [{"id": 10, "name": "n", "email": "e", "body": "b"}]


async def test_unknown_field_is_dropped():
    """A field nobody planned for is dropped too"""
    fetch_json, _ = fake(routes(1, [{"postId": 1, "id": 10, "name": "n", "email": "e", "body": "b", "likes": 3}]))
    post = await post_with_comments(fetch_json, 1)
    assert post["comments"] == [{"id": 10, "name": "n", "email": "e", "body": "b"}]


async def test_no_comments():
    """No comments gives an empty list, not a missing field"""
    fetch_json, _ = fake(routes(2, []))
    post = await post_with_comments(fetch_json, 2)
    assert post.get("comments") == []


async def test_two_requests():
    """The post and its nested comments are the only two requests"""
    fetch_json, calls = fake(routes(6, []))
    await post_with_comments(fetch_json, 6)
    assert sorted(calls) == ["/posts/6", "/posts/6/comments"]
