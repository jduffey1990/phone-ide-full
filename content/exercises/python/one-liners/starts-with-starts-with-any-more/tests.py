def test_starts_with():
    """starts_with"""
    assert starts_with("hello", "he") is True and starts_with("hello", "lo") is False


def test_starts_with_any():
    """starts_with_any"""
    assert starts_with_any("https://x", ["http://", "https://"]) is True and starts_with_any("ftp://x", ["http://"]) is False


def test_ends_with():
    """ends_with"""
    assert ends_with("hello", "lo") is True
