def test_repeating_pattern():
    """A repeating pattern: "abc" is the longest"""
    assert length_of_longest_substring("abcabcbb") == 3


def test_one_letter_repeated():
    """One letter repeated gives 1"""
    assert length_of_longest_substring("bbbbb") == 1


def test_answer_in_the_middle():
    """The answer sits in the middle: "wke" in "pwwkew" """
    assert length_of_longest_substring("pwwkew") == 3


def test_all_unique():
    """No repeats at all: the whole string"""
    assert length_of_longest_substring("abcdef") == 6


def test_stale_index():
    """A repeat left behind the window does not pull the left edge back: "abba" """
    assert length_of_longest_substring("abba") == 2


def test_jump_just_past_the_repeat():
    """The left edge moves just past the repeat, not to the current character: "dvdf" """
    assert length_of_longest_substring("dvdf") == 3


def test_repeat_of_the_first_character():
    """A character first seen at index 0 still counts as seen"""
    assert length_of_longest_substring("abca") == 3


def test_window_regrows():
    """The window grows again after a jump: "mzuxt" in "tmmzuxt" """
    assert length_of_longest_substring("tmmzuxt") == 5


def test_spaces_and_symbols():
    """Spaces and symbols are characters too"""
    assert length_of_longest_substring("a b!c") == 5


def test_single_character():
    """A single character is length 1"""
    assert length_of_longest_substring(" ") == 1


def test_empty():
    """An empty string is length 0"""
    assert length_of_longest_substring("") == 0


def test_long_string():
    """52,000 characters: the alphabet 2,000 times"""
    assert length_of_longest_substring("abcdefghijklmnopqrstuvwxyz" * 2000) == 26
