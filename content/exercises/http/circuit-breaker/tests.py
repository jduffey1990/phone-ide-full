class Service:
    """A fake service: `up` decides whether calls work. Counts calls."""

    def __init__(self):
        self.up = True
        self.calls = 0

    async def __call__(self):
        self.calls += 1
        if not self.up:
            raise ConnectionError("down")
        return "ok"


class Clock:
    def __init__(self):
        self.now = 0.0

    def __call__(self):
        return self.now


async def outcome(breaker, fn):
    """"ok", "open" for the circuit-open error, or the message of any other error."""
    try:
        return await breaker.call(fn)
    except CircuitOpen:
        return "open"
    except Exception as e:
        return str(e)


async def tripped(threshold=2, cooldown=10):
    """A breaker that has just opened at time 0 against a service that is down."""
    service, clock = Service(), Clock()
    service.up = False
    breaker = Breaker(threshold, cooldown, clock)
    for _ in range(threshold):
        await outcome(breaker, service)
    return breaker, service, clock


async def test_passes_through():
    """While closed, results and errors pass through unchanged"""
    service, clock = Service(), Clock()
    breaker = Breaker(3, 10, clock)
    assert await outcome(breaker, service) == "ok"
    service.up = False
    assert await outcome(breaker, service) == "down"


async def test_opens():
    """After threshold failures in a row, calls fail fast without reaching the service"""
    breaker, service, clock = await tripped(threshold=3)
    assert await outcome(breaker, service) == "open"
    assert service.calls == 3


async def test_success_resets():
    """Failures that are not in a row do not open it"""
    service, clock = Service(), Clock()
    breaker = Breaker(2, 10, clock)
    service.up = False
    await outcome(breaker, service)
    service.up = True
    await outcome(breaker, service)
    service.up = False
    assert await outcome(breaker, service) == "down"
    assert service.calls == 3


async def test_stays_open_until_cooldown():
    """Just short of the cooldown the breaker is still open"""
    breaker, service, clock = await tripped()
    clock.now = 9.9
    assert await outcome(breaker, service) == "open"


async def test_trial_closes():
    """At the cooldown one trial call goes through, and a success closes the breaker"""
    breaker, service, clock = await tripped()
    clock.now = 10.0
    service.up = True
    assert await outcome(breaker, service) == "ok"
    service.up = False
    assert await outcome(breaker, service) == "down"
    assert service.calls == 4


async def test_trial_fails():
    """A failed trial reopens for another full cooldown"""
    breaker, service, clock = await tripped()
    clock.now = 10.0
    assert await outcome(breaker, service) == "down"
    clock.now = 19.0
    assert await outcome(breaker, service) == "open"
    assert service.calls == 3
