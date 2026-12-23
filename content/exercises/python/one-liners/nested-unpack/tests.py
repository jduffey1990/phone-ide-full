def test_totals():
    """Each sku gets qty times price"""
    assert line_totals([("A1", (2, 3.5)), ("B2", (1, 10.0))]) == {"A1": 7.0, "B2": 10.0}


def test_zero_qty():
    """Zero quantity totals zero"""
    assert line_totals([("C3", (0, 4.0))]) == {"C3": 0.0}


def test_empty():
    """No lines"""
    assert line_totals([]) == {}
