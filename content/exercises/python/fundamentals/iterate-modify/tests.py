def test_drops_cancelled():
    out = drop_cancelled([
        {"id": 1, "status": "ok"},
        {"id": 2, "status": "cancelled"},
        {"id": 3, "status": "cancelled"},
        {"id": 4, "status": "ok"},
    ])
    assert out == [{"id": 1, "status": "ok"}, {"id": 4, "status": "ok"}]


def test_adjacent_cancels_all_removed():
    # the bug this drills would leave one of the adjacent cancels behind
    out = drop_cancelled([{"status": "cancelled"}, {"status": "cancelled"}])
    assert out == []


def test_does_not_mutate_input():
    data = [{"status": "ok"}, {"status": "cancelled"}]
    drop_cancelled(data)
    assert len(data) == 2


def test_empty():
    assert drop_cancelled([]) == []
