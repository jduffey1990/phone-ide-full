def test_pad_int():
    """pad_int"""
    assert pad_int(5, 3) == "005"


def test_align_right():
    """align_right"""
    assert align_right("ab", 5) == "   ab"


def test_align_left():
    """align_left"""
    assert align_left("ab", 5) == "ab   "
