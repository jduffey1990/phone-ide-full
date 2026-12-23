def test_enough():
    """Spare tiles are fine"""
    assert can_spell("tea", "eatx") == True


def test_repeated_letter_counts():
    """Each tile can only be used once"""
    assert can_spell("letter", "letrxyz") == False


def test_exactly_enough():
    """Exactly the needed tiles"""
    assert can_spell("letter", "rettel") == True


def test_empty_word():
    """Anything spells the empty word"""
    assert can_spell("", "") == True
