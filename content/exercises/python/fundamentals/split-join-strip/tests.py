def test_strips_each_field():
    assert normalize_row("  alice , 90 ,  ok  ") == ["alice", "90", "ok"]


def test_keeps_empty_fields():
    assert normalize_row("a,,b") == ["a", "", "b"]


def test_single_field():
    assert normalize_row("  solo  ") == ["solo"]
