def test_swap_case():
    """swap_case"""
    assert swap_case("aB") == "Ab"


def test_strip_ends():
    """strip_ends"""
    assert strip_ends("  a b  ") == "a b"


def test_strip_chars():
    """strip_chars"""
    assert strip_chars("xxhixx", "x") == "hi"
