def test_allows_up_to_the_limit():
    """The first max_calls calls work and return the result"""
    @rate_limit(max_calls=3)
    def double(x):
        return x * 2

    assert [double(1), double(2), double(3)] == [2, 4, 6]


def test_raises_after_the_limit():
    """The call after the limit raises RuntimeError"""
    @rate_limit(max_calls=2)
    def noop():
        return None

    noop()
    noop()
    try:
        noop()
    except RuntimeError:
        return
    assert False, "expected RuntimeError on the third call"


def test_blocked_call_does_not_run():
    """A blocked call never reaches the function"""
    seen = []

    @rate_limit(max_calls=1)
    def record(x):
        seen.append(x)

    record("a")
    try:
        record("b")
    except RuntimeError:
        pass
    assert seen == ["a"]


def test_each_function_has_its_own_count():
    """Two decorated functions do not share a counter"""
    @rate_limit(max_calls=1)
    def one():
        return 1

    @rate_limit(max_calls=1)
    def two():
        return 2

    assert one() == 1
    assert two() == 2


def test_keeps_the_name_and_docstring():
    """The wrapper keeps the original name and docstring"""
    @rate_limit(max_calls=1)
    def named():
        """the doc"""

    assert named.__name__ == "named"
    assert named.__doc__ == "the doc"
