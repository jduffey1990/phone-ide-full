def check(predicate):
    """Wrap a predicate so that a wrong type of answer counts as a failure instead of raising inside the checker."""
    def run(got):
        try:
            return bool(predicate(got))
        except Exception:
            return False
    return run


TILES = list("abcdefghij")


def test_draw():
    """k different items picked at random, no item picked twice."""
    for _ in range(20):
        got = draw(TILES, 3)
        assert check(lambda got: len(got) == 3 and len(set(got)) == 3 and set(got) <= set(TILES))(got)
    for _ in range(5):
        got = draw(["a", "b"], 2)
        assert check(lambda got: sorted(got) == ["a", "b"])(got)
    assert draw(TILES, 0) == []
