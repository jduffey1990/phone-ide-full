def test_mixed():
    """Each letter becomes its partner"""
    assert complement("ATTGC") == "TAACG"


def test_swap_does_not_undo():
    """A and T trade places, they do not both end up the same"""
    assert complement("AT") == "TA"


def test_twice_is_identity():
    """Complementing twice gives the original back"""
    assert complement(complement("GATTACA")) == "GATTACA"


def test_empty():
    """Empty stays empty"""
    assert complement("") == ""
