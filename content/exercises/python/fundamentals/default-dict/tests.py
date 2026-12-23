def test_sums_per_status():
    out = flatten_data([
        {"status": "debit",  "total": 75.0},
        {"status": "credit", "total": 150.0},
        {"status": "debit",  "total": 10.0},
    ])
    assert out == {"debit": 85.0, "credit": 150.0}


def test_single_status():
    out = flatten_data([
        {"status": "credit", "total": 1.0},
        {"status": "credit", "total": 2.5},
    ])
    assert out == {"credit": 3.5}


def test_empty():
    assert flatten_data([]) == {}
