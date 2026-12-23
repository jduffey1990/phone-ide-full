def test_fastest_first():
    """Lane numbers come back fastest first"""
    assert lane_order([61.2, 59.8, 60.4]) == [1, 2, 0]


def test_tie_keeps_lane_order():
    """A dead heat keeps the lower lane first"""
    assert lane_order([60.0, 59.0, 60.0]) == [1, 0, 2]


def test_already_ordered():
    """Already in order gives 0, 1, 2"""
    assert lane_order([1.0, 2.0, 3.0]) == [0, 1, 2]


def test_empty():
    """No swimmers"""
    assert lane_order([]) == []
