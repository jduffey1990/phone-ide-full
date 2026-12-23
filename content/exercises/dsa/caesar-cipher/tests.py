def test_forward():
    """Each letter moves forward by the shift"""
    assert caesar_cipher("abc", 1) == "bcd"


def test_case_and_punctuation():
    """Case is kept, and punctuation and spaces stay put"""
    assert caesar_cipher("Hello, World!", 3) == "Khoor, Zruog!"


def test_wraps_past_z():
    """Going past z wraps around to a"""
    assert caesar_cipher("xyz", 3) == "abc"


def test_wraps_per_case():
    """Each case wraps within its own alphabet"""
    assert caesar_cipher("Zz", 1) == "Aa"


def test_backward():
    """A negative shift moves letters backward"""
    assert caesar_cipher("bcd", -1) == "abc"


def test_wraps_past_a():
    """A negative shift wraps past a back to z"""
    assert caesar_cipher("abc", -1) == "zab"


def test_negative_beyond_26():
    """A negative shift larger than the alphabet still wraps"""
    assert caesar_cipher("ABC", -27) == "ZAB"


def test_zero():
    """A shift of 0 changes nothing"""
    assert caesar_cipher("abc", 0) == "abc"


def test_full_circle():
    """A shift of 26 is a full circle"""
    assert caesar_cipher("abc", 26) == "abc"


def test_one_past_full_circle():
    """A shift of 27 is the same as a shift of 1"""
    assert caesar_cipher("abc", 27) == "bcd"


def test_large_shift():
    """A shift of 1000 lands where 1000 mod 26 does"""
    assert caesar_cipher("a", 1000) == "m"


def test_large_negative_shift():
    """A shift of -1000 wraps the same way in the other direction"""
    assert caesar_cipher("a", -1000) == "o"


def test_billion():
    """A shift of a billion"""
    assert caesar_cipher("a", 1000000000) == "m"


def test_rot13():
    """A shift of 13 applied twice is the original"""
    assert caesar_cipher("The Quick Brown Fox", 13) == "Gur Dhvpx Oebja Sbk"


def test_digits():
    """Digits and punctuation are left alone"""
    assert caesar_cipher("123 !?", 7) == "123 !?"


def test_neighbours():
    """The characters right next to the letters in the character table are left alone"""
    assert caesar_cipher("[`{@", 4) == "[`{@"


def test_accented():
    """A letter outside A-Z and a-z is left alone"""
    assert caesar_cipher("café", 1) == "dbgé"


def test_empty():
    """An empty string gives an empty string"""
    assert caesar_cipher("", 5) == ""


def test_long():
    """100,000 characters"""
    assert caesar_cipher("az" * 50000, 1) == "ba" * 50000
