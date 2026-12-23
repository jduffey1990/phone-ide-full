class _Namespace:
    """Gives the checks below `m.name` access to the learner's functions."""

    def __getattr__(self, name):
        return globals()[name]


m = _Namespace()


def int_dd_ok(m):
    d = m.int_default_dict()
    d["x"] += 1
    return d["x"] == 1 and d["never"] == 0

def list_dd_ok(m):
    d = m.list_default_dict()
    d["x"].append(1)
    return d["x"] == [1] and d["never"] == []


def test_int_default_dict():
    """int_default_dict"""
    assert int_dd_ok(m)


def test_list_default_dict():
    """list_default_dict"""
    assert list_dd_ok(m)


def test_counts_with_defaultdict():
    """counts_with_defaultdict"""
    assert counts_with_defaultdict("abca") == {"a": 2, "b": 1, "c": 1}
