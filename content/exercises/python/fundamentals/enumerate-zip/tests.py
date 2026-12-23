def test_basic_ranks():
    out = leaderboard(["alice", "bob", "cara"], [90, 88, 95])
    assert out == ["1. alice (90)", "2. bob (88)", "3. cara (95)"]


def test_single():
    assert leaderboard(["solo"], [42]) == ["1. solo (42)"]


def test_empty():
    assert leaderboard([], []) == []
