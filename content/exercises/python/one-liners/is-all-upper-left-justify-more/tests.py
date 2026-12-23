def test_is_all_upper():
    """is_all_upper"""
    assert is_all_upper("AB") is True and is_all_upper("Ab") is False


def test_left_justify():
    """left_justify"""
    assert left_justify("ab", 5) == "ab   "


def test_right_justify():
    """right_justify"""
    assert right_justify("ab", 5) == "   ab"
