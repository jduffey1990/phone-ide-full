def test_runs():
    """Each run becomes its character and its length"""
    assert compress("aabcccccaaa") == "a2b1c5a3"


def test_last_run():
    """The last run is written even though nothing follows it"""
    assert compress("aaaab") == "a4b1"


def test_long_last_run():
    """A long run at the very end is counted in full"""
    assert compress("a" + "b" * 32) == "a1b32"


def test_no_repeats():
    """No repeats would double the length, so the original comes back"""
    assert compress("abc") == "abc"


def test_same_length():
    """A result of the same length is not shorter: aabb stays aabb"""
    assert compress("aabb") == "aabb"


def test_pair():
    """Two of one character stays as it is, a2 saves nothing"""
    assert compress("aa") == "aa"


def test_triple():
    """Three of one character is the shortest string worth compressing"""
    assert compress("aaa") == "a3"


def test_two_runs():
    """Two runs of three"""
    assert compress("aaabbb") == "a3b3"


def test_two_digit_count():
    """A run of 12 is written with both digits"""
    assert compress("a" * 12) == "a12"


def test_case_sensitive():
    """Upper and lower case are different characters"""
    assert compress("AAAaaa") == "A3a3"


def test_single():
    """A single character is returned as it is"""
    assert compress("a") == "a"


def test_empty():
    """An empty string gives an empty string"""
    assert compress("") == ""


def test_long_run():
    """100,000 of one character"""
    assert compress("x" * 100000) == "x100000"
