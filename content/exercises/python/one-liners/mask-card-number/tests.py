def test_full_number():
    """A 16 digit number shows only its last four"""
    assert mask("4111111111111234") == "************1234"


def test_exactly_four():
    """Four characters: nothing to hide"""
    assert mask("1234") == "1234"


def test_shorter_than_four():
    """Shorter than four: unchanged, nothing duplicated"""
    assert mask("12") == "12"


def test_empty():
    """Empty stays empty"""
    assert mask("") == ""


def test_length_kept():
    """The masked string is as long as the input"""
    assert len(mask("378282246310005")) == 15
