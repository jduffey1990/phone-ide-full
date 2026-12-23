def test_align_center():
    """align_center"""
    assert align_center("ab", 6) == "  ab  "


def test_as_binary():
    """as_binary"""
    assert as_binary(5) == "101"


def test_as_hex():
    """as_hex"""
    assert as_hex(255) == "ff"
