def test_mixed_week():
    """Waits of different lengths in one list"""
    assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]


def test_always_rising():
    """Rising every day: each wait is 1, the last is 0"""
    assert daily_temperatures([30, 40, 50, 60]) == [1, 1, 1, 0]


def test_always_falling():
    """Falling every day: nobody finds a warmer day"""
    assert daily_temperatures([90, 80, 70, 60]) == [0, 0, 0, 0]


def test_equal_is_not_warmer():
    """A day at the same temperature does not count as warmer"""
    assert daily_temperatures([70, 70, 71]) == [2, 1, 0]


def test_single_day():
    """A single day"""
    assert daily_temperatures([73]) == [0]
