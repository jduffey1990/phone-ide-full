def test_filters_and_lowercases():
    out = index_emails([
        {"name": "Alice", "email": "Alice@Example.COM", "active": True},
        {"name": "Bob",   "email": "BOB@x.io",          "active": False},
        {"name": "Cara",  "email": "cara@x.io",         "active": True},
    ])
    assert out == {"Alice": "alice@example.com", "Cara": "cara@x.io"}


def test_all_inactive():
    out = index_emails([{"name": "X", "email": "x@x.io", "active": False}])
    assert out == {}


def test_empty():
    assert index_emails([]) == {}
