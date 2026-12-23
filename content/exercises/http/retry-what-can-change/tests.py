def fake(*statuses):
    """A fake get that answers with each status in turn. Records the calls."""
    calls = []

    async def get(url):
        calls.append(url)
        return Response(statuses[len(calls) - 1], {}, f"try {len(calls)}")

    return get, calls


def fake_sleep():
    waits = []

    async def sleep(delay):
        waits.append(delay)

    return sleep, waits


async def attempt(*statuses):
    """Run with delays 1, 2, 3 and return (final status, final body, number of calls, waits)."""
    get, calls = fake(*statuses)
    sleep, waits = fake_sleep()
    response = await get_with_retry("u", get, sleep, [1, 2, 3])
    return [response.status, response.body, len(calls), waits]


async def test_ok_first_time():
    """A 200 is returned at once"""
    assert await attempt(200) == [200, "try 1", 1, []]


async def test_server_errors_retried():
    """503, 503, then 200: two retries, each after its own delay"""
    assert await attempt(503, 503, 200) == [200, "try 3", 3, [1, 2]]


async def test_429_retried():
    """429 Too Many Requests is retried"""
    assert await attempt(429, 200) == [200, "try 2", 2, [1]]


async def test_not_found_not_retried():
    """A 404 comes back at once"""
    assert await attempt(404, 200) == [404, "try 1", 1, []]


async def test_other_client_errors_not_retried():
    """400 and 409 come back at once"""
    assert await attempt(400, 200) == [400, "try 1", 1, []]
    assert await attempt(409, 200) == [409, "try 1", 1, []]


async def test_out_of_delays():
    """When the delays run out, the last failure is returned with no extra wait"""
    assert await attempt(500, 502, 503, 504, 200) == [504, "try 4", 4, [1, 2, 3]]
