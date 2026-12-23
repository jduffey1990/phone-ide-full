def test_collapse_spaces():
    """collapse_spaces"""
    assert collapse_spaces("a   b \n c") == "a b c"


def test_collapse_spaces_no_regex():
    """collapse_spaces_no_regex"""
    assert collapse_spaces_no_regex("  a   b \n c ") == "a b c"
