import asyncio
import re


def fake_api(count):
    """A fake list endpoint with `count` entries named p0, p1, ... Records offsets and the peak in flight."""
    state = {"offsets": [], "in_flight": 0, "peak": 0}

    async def fetch_json(url, **kwargs):
        match = re.fullmatch(r"https://api\.test/entries\?limit=(\d+)&offset=(\d+)", url)
        assert match, f"unexpected URL {url}"
        limit, offset = int(match[1]), int(match[2])
        state["offsets"].append(offset)
        state["in_flight"] += 1
        state["peak"] = max(state["peak"], state["in_flight"])
        # Later pages answer sooner, so order by arrival would be wrong.
        for _ in range(max(1, 5 - offset // limit)):
            await asyncio.sleep(0)
        state["in_flight"] -= 1
        names = [f"p{i}" for i in range(offset, min(offset + limit, count))]
        return {"count": count, "next": None, "results": [{"name": n, "url": "x"} for n in names]}

    return fetch_json, state


async def test_all_names_in_order():
    """Every name, in order, even when later pages answer first"""
    fetch_json, _ = fake_api(250)
    assert await all_names(fetch_json, page_size=100) == [f"p{i}" for i in range(250)]


async def test_first_page_alone():
    """The first page is fetched on its own, before any other"""
    fetch_json, state = fake_api(450)
    await all_names(fetch_json, page_size=100)
    assert state["offsets"][0] == 0


async def test_rest_in_parallel():
    """After page one, the remaining pages are in flight together"""
    fetch_json, state = fake_api(450)
    await all_names(fetch_json, page_size=100)
    assert state["peak"] == 4


async def test_exact_multiple():
    """200 entries at 100 per page is 2 requests"""
    fetch_json, state = fake_api(200)
    await all_names(fetch_json, page_size=100)
    assert sorted(state["offsets"]) == [0, 100]


async def test_one_page():
    """Fewer entries than a page is a single request"""
    fetch_json, state = fake_api(30)
    assert len(await all_names(fetch_json, page_size=100)) == 30
    assert state["offsets"] == [0]
