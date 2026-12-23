def test_override_wins():
    """Overrides replace defaults"""
    assert effective({"tz": "UTC", "lang": "en"}, {"tz": "MST"}) == {"tz": "MST", "lang": "en"}


def test_defaults_untouched():
    """The defaults dict is not changed"""
    defaults = {"tz": "UTC"}
    effective(defaults, {"tz": "MST", "beta": True})
    assert defaults == {"tz": "UTC"}


def test_key_order():
    """Default keys keep their positions, new keys go at the end"""
    assert list(effective({"a": 1, "b": 2}, {"c": 3, "a": 9})) == ["a", "b", "c"]


def test_returns_new():
    """A new dict, even with no overrides"""
    defaults = {"a": 1}
    assert effective(defaults, {}) is not defaults
