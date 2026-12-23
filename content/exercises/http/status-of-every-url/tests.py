import asyncio


def pairs(result):
    return [list(pair) for pair in result]


async def test_results_in_input_order():
    """Results line up with the input even when later URLs finish first"""

    async def get_status(url):
        for _ in range(3 - int(url[-1])):
            await asyncio.sleep(0)
        return 200 + int(url[-1])

    assert pairs(await fetch_all(["u1", "u2", "u3"], get_status)) == [["u1", 201], ["u2", 202], ["u3", 203]]


async def test_all_start_before_any_finishes():
    """Every request is started before the first one completes"""
    events = []

    async def get_status(url):
        events.append("start")
        await asyncio.sleep(0)
        events.append("end")
        return 200

    await fetch_all(["a", "b", "c"], get_status)
    assert events[:3] == ["start", "start", "start"]


async def test_one_failure_does_not_lose_the_rest():
    """A request that fails becomes null and the others still return"""

    async def get_status(url):
        await asyncio.sleep(0)
        if url == "bad":
            raise RuntimeError("boom")
        return 200

    assert pairs(await fetch_all(["ok", "bad", "ok2"], get_status)) == [["ok", 200], ["bad", None], ["ok2", 200]]


async def test_no_urls():
    """No URLs gives an empty list"""

    async def get_status(url):
        return 200

    assert pairs(await fetch_all([], get_status)) == []
