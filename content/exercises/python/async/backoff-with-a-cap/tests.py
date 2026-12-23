def make_call(outcomes):
    """A fake call that raises or returns the next outcome on each attempt."""
    state = {"calls": 0}

    async def call():
        outcome = outcomes[state["calls"]]
        state["calls"] += 1
        if isinstance(outcome, Exception):
            raise outcome
        return outcome

    return call, state


def make_sleep():
    waits = []

    async def sleep(seconds):
        waits.append(round(seconds, 6))

    return sleep, waits


async def test_first_try():
    """A call that works the first time does not wait"""
    call, _ = make_call(["ok"])
    sleep, waits = make_sleep()
    assert await with_retries(call, sleep) == "ok"
    assert waits == []


async def test_doubling():
    """Waits double after each failure"""
    call, _ = make_call([Transient(), Transient(), Transient(), "ok"])
    sleep, waits = make_sleep()
    assert await with_retries(call, sleep) == "ok"
    assert waits == [0.1, 0.2, 0.4]


async def test_cap():
    """No wait is longer than cap"""
    call, _ = make_call([Transient()] * 5 + ["ok"])
    sleep, waits = make_sleep()
    assert await with_retries(call, sleep, attempts=6, base=0.1, cap=0.5) == "ok"
    assert waits == [0.1, 0.2, 0.4, 0.5, 0.5]


async def test_gives_up():
    """After the last attempt the Transient error raises, with no wait after it"""
    last = Transient("still down")
    call, state = make_call([Transient(), Transient(), last])
    sleep, waits = make_sleep()
    try:
        await with_retries(call, sleep, attempts=3)
    except Transient as e:
        assert e is last
        assert state["calls"] == 3
        assert waits == [0.1, 0.2]
        return
    assert False, "expected the last Transient to raise"


async def test_other_errors_not_retried():
    """A non-transient error raises at once"""
    call, state = make_call([ValueError("bad input"), "ok"])
    sleep, waits = make_sleep()
    try:
        await with_retries(call, sleep)
    except ValueError:
        assert state["calls"] == 1
        assert waits == []
        return
    assert False, "expected the ValueError to raise"
