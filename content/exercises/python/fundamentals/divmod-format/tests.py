def test_basic():
    assert format_duration(3725) == "1h 02m 05s"


def test_padding():
    assert format_duration(59) == "0h 00m 59s"
    assert format_duration(0) == "0h 00m 00s"


def test_big_hours_not_padded():
    # 100 hours exactly
    assert format_duration(100 * 3600) == "100h 00m 00s"
