def test_one_replacement():
    """One replacement turns "AABA" into four of a kind"""
    assert character_replacement("AABABBA", 1) == 4


def test_whole_string():
    """Two replacements cover the whole of "ABAB" """
    assert character_replacement("ABAB", 2) == 4


def test_all_different():
    """All different letters: one replacement makes a pair"""
    assert character_replacement("ABCDE", 1) == 2


def test_keep_the_most_common_letter():
    """The letter kept is the most common in the window, not the first"""
    assert character_replacement("ABBB", 1) == 4


def test_replacements_in_the_middle():
    """Replacements can join two runs of the same letter"""
    assert character_replacement("AABCAAA", 2) == 7


def test_no_replacements():
    """With k = 0 the answer is the longest existing run"""
    assert character_replacement("AABBBA", 0) == 3


def test_already_uniform():
    """An already uniform string needs no replacements"""
    assert character_replacement("AAAA", 0) == 4


def test_k_larger_than_the_string():
    """The answer cannot be longer than the string"""
    assert character_replacement("AB", 5) == 2


def test_empty():
    """An empty string is length 0"""
    assert character_replacement("", 2) == 0


def test_long_string():
    """40,000 alternating letters, one replacement"""
    assert character_replacement("AB" * 20000, 1) == 3
