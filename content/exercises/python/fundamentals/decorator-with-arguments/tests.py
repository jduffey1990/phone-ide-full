def flaky(failures):
    """A function that raises ConnectionError `failures` times, then returns its argument."""
    state = {"calls": 0}

    def fetch(x, scale=1):
        state["calls"] += 1
        if state["calls"] <= failures:
            raise ConnectionError(f"attempt {state['calls']}")
        return x * scale

    return fetch, state


def test_succeeds_after_failures():
    """Two failures then success, within three attempts"""
    fetch, state = flaky(2)
    assert retry(3)(fetch)(21, scale=2) == 42
    assert state["calls"] == 3


def test_first_try():
    """No retries when the first attempt works"""
    fetch, state = flaky(0)
    retry(3)(fetch)(1)
    assert state["calls"] == 1


def test_gives_up_with_last_error():
    """When every attempt fails, the last error reaches the caller"""
    fetch, state = flaky(5)
    try:
        retry(2)(fetch)(1)
        raised = None
    except ConnectionError as e:
        raised = str(e)
    assert raised == "attempt 2"
    assert state["calls"] == 2


def test_decorator_syntax_keeps_name():
    """Works with @ syntax and keeps the name"""
    @retry(2)
    def ping():
        return "pong"

    assert (ping(), ping.__name__) == ("pong", "ping")
