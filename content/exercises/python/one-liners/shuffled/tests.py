def check(predicate):
    """Wrap a predicate so that a wrong type of answer counts as a failure instead of raising inside the checker."""
    def run(got):
        try:
            return bool(predicate(got))
        except Exception:
            return False
    return run


DECK = list(range(20))


def test_shuffled():
    """A NEW list with the same items in random order. items itself must not change."""
    for _ in range(5):
        args = [DECK]
        got = shuffled(*args)
        assert check(lambda got: got != DECK and sorted(got) == DECK)(got)
        assert args[0] == DECK
        assert args[0] is not got
    args = [[]]
    got = shuffled(*args)
    assert got == []
    assert args[0] == []
    assert args[0] is not got
