def check(predicate):
    """Wrap a predicate so that a wrong type of answer counts as a failure instead of raising inside the checker."""
    def run(got):
        try:
            return bool(predicate(got))
        except Exception:
            return False
    return run


def test_binary_parser():
    """Return a function that reads base-2 text ('101' -> 5), made by pre-filling an argument of """
    got = binary_parser()
    assert check(lambda got: (got("101"), got("0"), got("1111")) == (5, 0, 15))(got)
