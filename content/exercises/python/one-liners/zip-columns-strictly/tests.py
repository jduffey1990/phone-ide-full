def response(times, temps):
    return {"latitude": 52.52, "hourly": {"time": times, "temperature_2m": temps}}


def test_pairs():
    """Pairs each time with its temperature"""
    data = response(["t0", "t1"], [14.2, 13.8])
    assert hourly_rows(data) == [("t0", 14.2), ("t1", 13.8)]


def test_skips_null():
    """Hours with a null temperature are skipped"""
    data = response(["t0", "t1", "t2"], [14.2, None, 13.1])
    assert hourly_rows(data) == [("t0", 14.2), ("t2", 13.1)]


def test_keeps_zero():
    """0.0 degrees is a temperature, not a missing one"""
    data = response(["t0", "t1"], [0.0, -1.5])
    assert hourly_rows(data) == [("t0", 0.0), ("t1", -1.5)]


def test_mismatch_raises():
    """Columns of different lengths raise ValueError instead of dropping hours"""
    data = response(["t0", "t1", "t2"], [14.2, 13.8])
    try:
        hourly_rows(data)
    except ValueError:
        return
    assert False, "3 times and 2 temperatures should raise ValueError"
