def test_single_pair():
    """A single pair"""
    assert is_valid("()") == True


def test_three_kinds_side_by_side():
    """Three kinds of bracket side by side"""
    assert is_valid("()[]{}") == True


def test_nested():
    """Brackets nested inside each other"""
    assert is_valid("{[()]}") == True


def test_wrong_kind_of_closer():
    """A closer of the wrong kind"""
    assert is_valid("(]") == False


def test_right_counts_wrong_order():
    """Right counts, wrong order: ([)]"""
    assert is_valid("([)]") == False


def test_opener_left_open():
    """An opener that is never closed"""
    assert is_valid("(()") == False


def test_closer_with_nothing_open():
    """A closer with nothing open"""
    assert is_valid("]") == False


def test_closer_before_its_opener():
    """A closer that comes before its opener"""
    assert is_valid(")(") == False


def test_one_closer_too_many():
    """One closer too many at the end"""
    assert is_valid("())") == False


def test_empty_string():
    """The empty string is valid"""
    assert is_valid("") == True


def test_deep_nesting():
    """6,000 brackets deep"""
    assert is_valid("([" * 3000 + "])" * 3000) == True
