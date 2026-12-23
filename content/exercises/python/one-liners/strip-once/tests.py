class _Line(str):
    """A str that counts how often it is stripped."""
    calls = 0

    def strip(self, *args):
        _Line.calls += 1
        return str.strip(self, *args)


def test_strips_and_drops():
    """Whitespace trimmed, blank lines gone"""
    assert nonblank(["  a ", "   ", "b"]) == ["a", "b"]


def test_one_strip_per_line():
    """Each line is stripped exactly once"""
    _Line.calls = 0
    nonblank([_Line(" x "), _Line("  "), _Line("y")])
    assert _Line.calls == 3


def test_empty_string_dropped():
    """An empty line is dropped"""
    assert nonblank(["", "z"]) == ["z"]
