import asyncio


def fake_users():
    """A fake /users/<id> endpoint. Records ids asked for and the peak in flight."""
    state = {"asked": [], "in_flight": 0, "peak": 0}

    async def fetch_json(url, **kwargs):
        user_id = int(url.rsplit("/", 1)[1])
        state["asked"].append(user_id)
        state["in_flight"] += 1
        state["peak"] = max(state["peak"], state["in_flight"])
        await asyncio.sleep(0)
        state["in_flight"] -= 1
        return {"id": user_id, "name": f"User {user_id}"}

    return fetch_json, state


def make_posts(user_ids):
    return [{"id": i + 1, "userId": uid, "title": f"post {i + 1}"} for i, uid in enumerate(user_ids)]


async def test_authors_attached():
    """Each post gets its author's name, in the original order"""
    fetch_json, _ = fake_users()
    result = await posts_with_authors(make_posts([2, 1, 2]), fetch_json)
    assert [[p["id"], p["author"]] for p in result] == [[1, "User 2"], [2, "User 1"], [3, "User 2"]]


async def test_one_request_per_user():
    """Ten posts by two users make two requests"""
    fetch_json, state = fake_users()
    await posts_with_authors(make_posts([1, 1, 2, 1, 2, 2, 1, 1, 2, 1]), fetch_json)
    assert sorted(state["asked"]) == [1, 2]


async def test_requests_overlap():
    """The user requests run at the same time"""
    fetch_json, state = fake_users()
    await posts_with_authors(make_posts([1, 2, 3, 1]), fetch_json)
    assert state["peak"] == 3


async def test_other_fields_kept():
    """Each result keeps the post's own fields"""
    fetch_json, _ = fake_users()
    result = await posts_with_authors(make_posts([1]), fetch_json)
    assert result == [{"id": 1, "userId": 1, "title": "post 1", "author": "User 1"}]


async def test_input_untouched():
    """The posts passed in are not changed"""
    fetch_json, _ = fake_users()
    posts = make_posts([1])
    await posts_with_authors(posts, fetch_json)
    assert posts == [{"id": 1, "userId": 1, "title": "post 1"}]
