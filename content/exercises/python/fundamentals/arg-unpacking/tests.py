def test_positional_and_keyword():
    assert call_with(lambda a, b, c: a + b + c, [1, 2], {"c": 3}) == 6


def test_only_positional():
    assert call_with(lambda x: x.upper(), ["hi"], {}) == "HI"


def test_only_keyword():
    assert call_with(lambda **kw: sorted(kw.items()), [], {"b": 2, "a": 1}) == [("a", 1), ("b", 2)]
