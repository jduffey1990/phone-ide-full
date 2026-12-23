_NUMBERS = [str(i) for i in range(2000)]
_LONG = " ".join(_NUMBERS)
_LONG_REVERSED = " ".join(reversed(_NUMBERS))


def test_last_to_first():
    """Words come back last to first"""
    assert reverse_words("the sky is blue") == "blue is sky the"


def test_outer_spaces():
    """Leading and trailing spaces are dropped"""
    assert reverse_words("  hello world  ") == "world hello"


def test_repeated_spaces():
    """A run of spaces between words becomes one space"""
    assert reverse_words("a good   example") == "example good a"


def test_spaces_everywhere():
    """Spaces on both ends and in the middle at once"""
    assert reverse_words("  x  y ") == "y x"


def test_single_word():
    """A single word is returned as it is"""
    assert reverse_words("a") == "a"


def test_empty():
    """An empty string gives an empty string"""
    assert reverse_words("") == ""


def test_only_spaces():
    """A string of only spaces gives an empty string"""
    assert reverse_words("     ") == ""


def test_many_words():
    """2,000 words"""
    assert reverse_words(_LONG) == _LONG_REVERSED
