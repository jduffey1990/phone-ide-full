def test_short_run():
    """One 0 and one 1 next to each other make a run of 2"""
    assert longest_balanced([0, 1, 0]) == 2


def test_whole_list():
    """The whole list can be balanced"""
    assert longest_balanced([0, 0, 1, 0, 1, 1]) == 6


def test_from_the_start():
    """A balanced run that starts at index 0 counts"""
    assert longest_balanced([1, 1, 0, 0, 1]) == 4


def test_run_in_the_middle():
    """The run can sit in the middle"""
    assert longest_balanced([1, 1, 1, 0, 1, 0, 1, 1]) == 4


def test_run_at_the_end():
    """The run can end at the last bit"""
    assert longest_balanced([1, 1, 1, 0, 0]) == 4


def test_keep_the_first_position():
    """The longest run uses the earliest position of a balance, not the latest"""
    assert longest_balanced([0, 0, 1, 0, 0, 0, 1, 1]) == 6


def test_first_seen_at_index_zero():
    """A balance first seen at index 0 is still found later"""
    assert longest_balanced([1, 1, 0]) == 2


def test_none():
    """All the same bit has no balanced run"""
    assert longest_balanced([1, 1, 1]) == 0


def test_empty():
    """An empty list gives 0"""
    assert longest_balanced([]) == 0


def test_long_list():
    """50,000 alternating bits are balanced end to end"""
    assert longest_balanced([0, 1] * 25000) == 50000
