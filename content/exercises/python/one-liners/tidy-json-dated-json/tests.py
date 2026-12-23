from datetime import date, datetime, timedelta, timezone


def test_tidy_json():
    """JSON text with the keys in alphabetical order and each nesting level indented by 2 spaces."""
    assert tidy_json({"b": 1, "a": [1, 2]}) == '{\n  "a": [\n    1,\n    2\n  ],\n  "b": 1\n}'
    assert tidy_json({"z": {"y": 1, "x": 2}}) == '{\n  "z": {\n    "x": 2,\n    "y": 1\n  }\n}'
    assert tidy_json({}) == "{}"


def test_dated_json():
    """JSON text for a dict that holds date objects, each written as its plain string form: {'whe"""
    assert dated_json({"when": date(2024, 3, 10), "n": 1}) == '{"when": "2024-03-10", "n": 1}'
    assert dated_json({"plain": "text"}) == '{"plain": "text"}'
