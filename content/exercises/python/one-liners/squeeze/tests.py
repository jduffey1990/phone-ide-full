def test_squeeze():
    """Turn every run of whitespace into one space. The ends are not trimmed: '  hi  ' -> ' hi '."""
    assert squeeze("a  b\t\nc") == "a b c"
    assert squeeze("  hi  ") == " hi "
    assert squeeze("tidy text") == "tidy text"
