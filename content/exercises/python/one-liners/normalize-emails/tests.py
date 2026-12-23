def test_normalize_emails():
    """Emails are case-insensitive: make each one all lowercase."""
    assert normalize_emails(["Bob@X.COM", "a@b.io"]) == ["bob@x.com", "a@b.io"]
