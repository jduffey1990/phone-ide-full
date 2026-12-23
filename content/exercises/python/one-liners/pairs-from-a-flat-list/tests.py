def test_pairs():
    """Keys and values alternate"""
    assert as_dict(["host", "db", "port", "5432"]) == {"host": "db", "port": "5432"}


def test_one_pair():
    """A single pair"""
    assert as_dict(["mode", "fast"]) == {"mode": "fast"}


def test_empty():
    """No settings"""
    assert as_dict([]) == {}
