from collections import Counter


class _Namespace:
    """Gives the checks below `m.name` access to the learner's functions."""

    def __getattr__(self, name):
        return globals()[name]


m = _Namespace()


def counter_missing_ok(m):
    return m.count_of_missing(Counter("ab"), "z") == 0


def test_counts():
    """counts"""
    assert counts("abca") == {"a": 2, "b": 1, "c": 1}


def test_count_of_missing():
    """count_of_missing"""
    assert counter_missing_ok(m)


def test_most_common_pairs():
    """most_common_pairs"""
    assert most_common_pairs("abbbcc", 2) == [("b", 3), ("c", 2)]
