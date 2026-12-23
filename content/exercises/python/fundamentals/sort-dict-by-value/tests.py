def test_value_desc_then_name_asc():
    assert rank_by_value({"alice": 5, "bob": 9, "cara": 5}) == ["bob", "alice", "cara"]


def test_single():
    assert rank_by_value({"solo": 1}) == ["solo"]


def test_empty():
    assert rank_by_value({}) == []
