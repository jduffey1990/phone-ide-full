def test_to_json():
    """to_json"""
    assert to_json({"a": [1, None]}) == '{"a": [1, null]}'


def test_from_json():
    """from_json"""
    assert from_json('{"a": [1, null]}') == {"a": [1, None]}


def test_pretty_json():
    """pretty_json"""
    assert pretty_json({"b": 1, "a": 2}) == '{\n  "a": 2,\n  "b": 1\n}'
