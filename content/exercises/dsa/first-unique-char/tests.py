def test_first_character():
    """The first character is the unique one"""
    assert first_unique_char("notebook") == 0


def test_in_the_middle():
    """The unique character sits after some repeated ones"""
    assert first_unique_char("level") == 2


def test_none_unique():
    """Every character repeats"""
    assert first_unique_char("aabb") == -1


def test_empty():
    """An empty string has no unique character"""
    assert first_unique_char("") == -1


def test_single_character():
    """A single character is unique"""
    assert first_unique_char("z") == 0


def test_last_character():
    """The unique character is the last one"""
    assert first_unique_char("aabbc") == 4


def test_repeat_comes_later():
    """A character whose repeat comes later is not unique: abcabcd"""
    assert first_unique_char("abcabcd") == 6


def test_earliest_of_several():
    """With several unique characters the earliest index wins"""
    assert first_unique_char("xaybx") == 1


def test_three_of_a_kind():
    """A character seen three times is not unique"""
    assert first_unique_char("dddccdbba") == 8


def test_long_string():
    """100,001 characters with the unique one last"""
    assert first_unique_char("ab" * 50000 + "c") == 100000
