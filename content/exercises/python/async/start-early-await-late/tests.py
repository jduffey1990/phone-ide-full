import asyncio


def make_fakes(ads_steps=4):
    """Fakes that log start and end events; each takes a few turns of the event loop."""
    log = []

    async def step(name, turns, value):
        log.append(f"{name} start")
        for _ in range(turns):
            await asyncio.sleep(0)
        log.append(f"{name} end")
        return value

    async def fetch_user(user_id):
        return await step("user", 2, {"id": user_id})

    async def fetch_posts(user):
        return await step("posts", 2, [f"post by {user['id']}"])

    async def fetch_ads():
        return await step("ads", ads_steps, ["ad"])

    return log, fetch_user, fetch_posts, fetch_ads


async def test_result():
    """Returns the user, their posts, and the ads"""
    log, *fakes = make_fakes()
    page = await load_page(7, *fakes)
    assert page == {"user": {"id": 7}, "posts": ["post by 7"], "ads": ["ad"]}


async def test_ads_overlap():
    """Ads start before the user has finished loading"""
    log, *fakes = make_fakes()
    await load_page(7, *fakes)
    assert log.index("ads start") < log.index("user end")


async def test_posts_wait_for_user():
    """Posts still start only after the user is loaded"""
    log, *fakes = make_fakes()
    await load_page(7, *fakes)
    assert log.index("user end") < log.index("posts start")


async def test_slow_ads():
    """Ads that take longer than everything else are still waited for"""
    log, *fakes = make_fakes(ads_steps=10)
    page = await load_page(7, *fakes)
    assert page["ads"] == ["ad"]
