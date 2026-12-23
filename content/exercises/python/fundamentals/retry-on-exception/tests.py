import time


def flaky(fail_times, result="ok"):
    state = {"calls": 0}

    def call():
        state["calls"] += 1
        if state["calls"] <= fail_times:
            raise ValueError(f"fail {state['calls']}")
        return result

    return call, state


def test_succeeds_after_failures():
    """A function that fails twice then works succeeds within three tries"""
    call, state = flaky(2)
    assert retry(times=3)(call)() == "ok"
    assert state["calls"] == 3


def test_stops_on_first_success():
    """A function that works is called once"""
    call, state = flaky(0)
    retry(times=5)(call)()
    assert state["calls"] == 1


def test_raises_the_last_exception():
    """After all attempts fail, the last exception is raised"""
    call, state = flaky(10)
    try:
        retry(times=3)(call)()
    except ValueError as e:
        assert str(e) == "fail 3"
    else:
        assert False, "expected ValueError"
    assert state["calls"] == 3


def test_delay_only_between_attempts():
    """It sleeps between attempts and not after the last"""
    slept = []
    real_sleep = time.sleep
    time.sleep = slept.append
    try:
        call, _ = flaky(10)
        try:
            retry(times=3, delay=0.5)(call)()
        except ValueError:
            pass
    finally:
        time.sleep = real_sleep
    assert slept == [0.5, 0.5]


def test_arguments_and_name_pass_through():
    """Arguments reach the function and its name is kept"""
    @retry(times=2)
    def add(a, b=0):
        return a + b

    assert add(1, b=2) == 3
    assert add.__name__ == "add"
