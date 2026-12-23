def test_day_major():
    """All of Monday comes before Tuesday"""
    assert slots(["Mon", "Tue"], [9, 10]) == ["Mon 9:00", "Mon 10:00", "Tue 9:00", "Tue 10:00"]


def test_one_day():
    """One day, hours in the order given"""
    assert slots(["Fri"], [14, 8]) == ["Fri 14:00", "Fri 8:00"]


def test_no_hours():
    """No hours, no slots"""
    assert slots(["Mon", "Tue"], []) == []
