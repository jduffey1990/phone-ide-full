def test_merges_and_overrides():
    out = summarize(["alice", 90, 85, 77], {"team": "unknown", "passed": False})
    assert out == {"team": "unknown", "passed": True, "name": "alice", "avg": 84.0}


def test_avg_is_float():
    out = summarize(["bob", 50, 50], {"passed": False})
    assert isinstance(out["avg"], float)
    assert out["avg"] == 50.0
    assert out["passed"] is False        # 50 < 60


def test_no_scores_no_zero_division():
    out = summarize(["empty"], {"passed": True})
    assert out["avg"] == 0.0
    assert out["passed"] is False        # 0 < 60, overrides the default True


def test_does_not_mutate_defaults():
    defaults = {"team": "unknown", "passed": False}
    summarize(["alice", 100], defaults)
    assert defaults == {"team": "unknown", "passed": False}
