def test_go():
    """go with one direction moves"""
    assert route("go north") == "moving north"


def test_go_needs_exactly_one():
    """go with no direction, or two words, is unknown"""
    assert (route("go"), route("go north fast")) == ("unknown", "unknown")


def test_take_counts():
    """take counts its items"""
    assert (route("take key"), route("take key lamp")) == ("taking 1", "taking 2")


def test_take_needs_an_item():
    """take on its own is unknown"""
    assert route("take") == "unknown"


def test_quit_and_exit():
    """Both spellings say bye, surrounding spaces ignored"""
    assert (route("quit"), route("  exit ")) == ("bye", "bye")


def test_prefix_is_not_a_command():
    """A word that only starts with a command is unknown"""
    assert (route("gone fishing"), route("quitter")) == ("unknown", "unknown")


def test_empty():
    """Empty input is unknown"""
    assert route("") == "unknown"
