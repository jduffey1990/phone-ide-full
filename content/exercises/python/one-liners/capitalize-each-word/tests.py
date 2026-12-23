def test_basic():
    """Every word gets a leading capital"""
    assert headline("the old man") == "The Old Man"


def test_apostrophe():
    """An apostrophe is not a word break"""
    assert headline("it's ann's") == "It's Ann's"


def test_rest_untouched():
    """Capitals inside a word stay capitals"""
    assert headline("a USB hub by McKee") == "A USB Hub By McKee"


def test_double_space():
    """Two spaces in a row stay two spaces"""
    assert headline("a  b") == "A  B"


def test_empty():
    """Empty text stays empty"""
    assert headline("") == ""
