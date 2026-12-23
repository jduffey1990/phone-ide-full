def test_ascending():
    """In place: order smallest to largest."""
    args = [[3, 1, 2]]
    ascending(*args)
    assert args[0] == [1, 2, 3]
    args = [[]]
    ascending(*args)
    assert args[0] == []


def test_longest_first():
    """In place: order by length, longest first. Equal lengths keep their original order."""
    args = [["bb", "a", "cc", "dddd"]]
    longest_first(*args)
    assert args[0] == ["dddd", "bb", "cc", "a"]


def test_alphabetical():
    """In place: order A to Z ignoring case, so 'apple' comes before 'Banana'."""
    args = [["cherry", "Banana", "apple"]]
    alphabetical(*args)
    assert args[0] == ["apple", "Banana", "cherry"]
