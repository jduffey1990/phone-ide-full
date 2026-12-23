def stream(lines):
    """Yields the lines, then fails if anyone reads past them."""
    yield from lines
    raise AssertionError("read past the first error")


def test_finds_first():
    """The first matching line is returned"""
    assert first_error(["INFO a", "ERROR b", "ERROR c"]) == "ERROR b"


def test_stops_reading():
    """Nothing after the first match is read"""
    assert first_error(stream(["INFO up", "ERROR disk full"])) == "ERROR disk full"


def test_none():
    """No error line gives None"""
    assert first_error(["INFO a", "WARN b"]) is None
