def check(predicate):
    """Wrap a predicate so that a wrong type of answer counts as a failure instead of raising inside the checker."""
    def run(got):
        try:
            return bool(predicate(got))
        except Exception:
            return False
    return run


def test_roll():
    """A random die roll: an int from 1 to 6, both ends included, with no off-by-one adjustment t"""
    for _ in range(50):
        got = roll()
        assert check(lambda got: type(got) is int and 1 <= got <= 6)(got)
