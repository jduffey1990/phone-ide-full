def test_latest_value_first_order():
    """One change per id, latest value, first-changed order"""
    changes = [
        {"id": "a", "value": "1"},
        {"id": "b", "value": "1"},
        {"id": "a", "value": "2"},
    ]
    assert coalesce(changes) == [{"id": "a", "value": "2"}, {"id": "b", "value": "1"}]


def test_numeric_ids_keep_arrival_order():
    """Numeric ids keep the order they arrived in"""
    changes = [
        {"id": "10", "value": "x"},
        {"id": "2", "value": "y"},
        {"id": "10", "value": "z"},
    ]
    assert [change["id"] for change in coalesce(changes)] == ["10", "2"]


def test_many_edits_to_one_id():
    """Three edits to one id leave only the last"""
    changes = [
        {"id": "a", "value": "1"},
        {"id": "a", "value": "2"},
        {"id": "b", "value": "9"},
        {"id": "a", "value": "3"},
    ]
    assert coalesce(changes) == [{"id": "a", "value": "3"}, {"id": "b", "value": "9"}]


def test_no_changes():
    """No changes, nothing to send"""
    assert coalesce([]) == []
