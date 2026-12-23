def test_not_alphabetical():
    """WARN comes before INFO, which alphabetical order would reverse"""
    entries = [{"level": "INFO"}, {"level": "ERROR"}, {"level": "WARN"}]
    assert [e["level"] for e in by_severity(entries)] == ["ERROR", "WARN", "INFO"]


def test_stable_within_level():
    """Entries of one level stay in log order"""
    entries = [
        {"level": "INFO", "msg": "a"},
        {"level": "ERROR", "msg": "b"},
        {"level": "INFO", "msg": "c"},
        {"level": "ERROR", "msg": "d"},
    ]
    assert [e["msg"] for e in by_severity(entries)] == ["b", "d", "a", "c"]
