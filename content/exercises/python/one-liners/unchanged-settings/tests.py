def test_same_value():
    """Keys with the same value are kept"""
    assert unchanged({"a": 1, "b": 2}, {"a": 1, "b": 5}) == {"a": 1}


def test_changed_value_dropped():
    """A key in both with a new value is left out"""
    assert unchanged({"tz": "UTC"}, {"tz": "MST"}) == {}


def test_added_and_removed():
    """Keys in only one version are left out"""
    assert unchanged({"x": 1, "y": 2}, {"y": 2, "z": 3}) == {"y": 2}


def test_none_values():
    """None is a value like any other"""
    assert unchanged({"proxy": None}, {"proxy": None}) == {"proxy": None}
