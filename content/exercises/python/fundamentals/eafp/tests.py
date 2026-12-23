def test_full_path():
    assert safe_lookup({"a": {"b": {"c": 1}}}, ["a", "b", "c"]) == 1


def test_missing_key():
    assert safe_lookup({"a": {}}, ["a", "b"]) is None


def test_non_dict_level():
    # 5["b"] would raise TypeError -> caught -> None
    assert safe_lookup({"a": 5}, ["a", "b"]) is None


def test_empty_path_returns_data():
    assert safe_lookup({"x": 1}, []) == {"x": 1}
