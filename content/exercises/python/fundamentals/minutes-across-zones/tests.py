def test_flight():
    """Departure and arrival in different zones"""
    assert minutes_between("2025-06-01T22:30:00-06:00", "2025-06-02T06:15:00-04:00") == 345


def test_same_instant():
    """9:00 in Denver is 16:00 in Paris on that day"""
    assert minutes_between("2025-03-10T09:00:00-06:00", "2025-03-10T16:00:00+01:00") == 0


def test_utc_z():
    """A Z suffix means UTC"""
    assert minutes_between("2025-01-01T00:00:00Z", "2025-01-01T01:30:00+01:00") == 30


def test_same_offset():
    """Same offset is plain subtraction"""
    assert minutes_between("2025-01-01T08:00:00-07:00", "2025-01-01T09:45:00-07:00") == 105
