def test_parse_json():
    """Turn JSON text into Python objects: '{'ok': true, 'n': null}' -> {'ok': True, 'n': None}."""
    assert parse_json('{"a": [1, 2], "ok": true, "n": null}') == {"a": [1, 2], "ok": True, "n": None}
    assert parse_json("[]") == []
    assert parse_json('"hi"') == "hi"
