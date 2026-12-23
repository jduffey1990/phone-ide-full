def test_none_last():
    """Undated tasks come after dated ones"""
    tasks = [{"due": None}, {"due": "2025-02-01"}, {"due": "2025-01-15"}]
    assert [t["due"] for t in by_due(tasks)] == ["2025-01-15", "2025-02-01", None]


def test_undated_keep_order():
    """Undated tasks keep their original order"""
    tasks = [{"due": None, "id": 1}, {"due": "2025-01-01", "id": 2}, {"due": None, "id": 3}]
    assert [t["id"] for t in by_due(tasks)] == [2, 1, 3]


def test_all_dated():
    """Plain date order when every task has one"""
    tasks = [{"due": "2025-03-01"}, {"due": "2024-12-31"}]
    assert [t["due"] for t in by_due(tasks)] == ["2024-12-31", "2025-03-01"]
