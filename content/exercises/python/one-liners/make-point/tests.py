def check(predicate):
    """Wrap a predicate so that a wrong type of answer counts as a failure instead of raising inside the checker."""
    def run(got):
        try:
            return bool(predicate(got))
        except Exception:
            return False
    return run


def test_make_point():
    """A tuple (x, y) whose parts can also be read by name, as .x and .y, without writing a class"""
    got = make_point(3, 4)
    assert check(lambda got: got == (3, 4) and (got.x, got.y) == (3, 4))(got)
    got = make_point(-1, 0)
    assert check(lambda got: got == (-1, 0) and (got.x, got.y) == (-1, 0))(got)
