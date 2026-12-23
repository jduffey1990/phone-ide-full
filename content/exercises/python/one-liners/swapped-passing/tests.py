def test_swapped():
    """A new dict with each pair turned around: {'a': 1} -> {1: 'a'}."""
    assert swapped({"a": 1, "b": 2}) == {1: "a", 2: "b"}


def test_passing():
    """The names whose score is at least cutoff."""
    assert passing({"ann": 90, "bob": 59, "cy": 60}, 60) == ["ann", "cy"]
