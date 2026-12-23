import asyncio

from phone_ide import FetchError


def fake_api(statuses=None, crash=()):
    """A fake fetch_json: statuses maps id to an error status; ids in crash raise TypeError. Tracks the peak in flight."""
    statuses = statuses or {}
    state = {"in_flight": 0, "peak": 0}

    async def fetch_json(url, **kwargs):
        user_id = int(url.rsplit("/", 1)[1])
        state["in_flight"] += 1
        state["peak"] = max(state["peak"], state["in_flight"])
        await asyncio.sleep(0)
        state["in_flight"] -= 1
        if user_id in crash:
            raise TypeError("a bug in the code")
        if user_id in statuses:
            raise FetchError(statuses[user_id], url)
        return {"id": user_id}

    return fetch_json, state


async def test_all_ok():
    """Every user that exists is returned by id"""
    fetch_json, _ = fake_api()
    users, failed = await fetch_users([1, 2], fetch_json)
    assert users == {1: {"id": 1}, 2: {"id": 2}}
    assert failed == {}


async def test_http_failures_reported():
    """Error statuses are listed by id, and the rest still come back"""
    fetch_json, _ = fake_api(statuses={2: 404, 3: 503})
    users, failed = await fetch_users([1, 2, 3, 4], fetch_json)
    assert sorted(users) == [1, 4]
    assert failed == {2: 404, 3: 503}


async def test_bugs_raise():
    """A failure that is not an HTTP status is not hidden as a failed item"""
    fetch_json, _ = fake_api(crash={2})
    try:
        await fetch_users([1, 2, 3], fetch_json)
    except TypeError:
        return
    assert False, "a TypeError should stop the call, not be listed as a failed id"


async def test_capped_and_concurrent():
    """Exactly `limit` requests are in flight at the peak"""
    fetch_json, state = fake_api()
    await fetch_users(list(range(1, 13)), fetch_json, limit=4)
    assert state["peak"] == 4
