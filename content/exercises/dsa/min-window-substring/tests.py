def test_window_at_the_end():
    """A later, shorter window beats the first one found"""
    assert min_window("ADOBECODEBANC", "ABC") == "BANC"


def test_any_order():
    """The characters of t can appear in any order"""
    assert min_window("aaabaaddae", "aed") == "dae"


def test_extra_characters_inside():
    """Extra characters inside the window are fine"""
    assert min_window("aabbcc", "abc") == "abbc"


def test_surplus_on_the_left():
    """Surplus copies on the left are dropped"""
    assert min_window("aaab", "ab") == "ab"


def test_repeated_character():
    """A character twice in t is needed twice"""
    assert min_window("abca", "aa") == "abca"


def test_not_enough_copies():
    """Too few copies of a repeated character means no window"""
    assert min_window("a", "aa") == ""


def test_missing_character():
    """A character that s does not have means no window"""
    assert min_window("abc", "z") == ""


def test_t_longer_than_s():
    """t longer than s means no window"""
    assert min_window("ab", "abc") == ""


def test_whole_string():
    """The whole string can be the answer"""
    assert min_window("abc", "cba") == "abc"


def test_single_character():
    """A one-character t finds that character"""
    assert min_window("xyz", "y") == "y"


def test_case_matters():
    """Upper and lower case are different characters"""
    assert min_window("aAbB", "AB") == "AbB"


def test_long_string():
    """40,001 characters, the only window is the last three"""
    assert min_window("ab" * 20000 + "c", "abc") == "abc"
