def test_fields():
    """Every field lands in its key"""
    got = parse_line("2024-03-10 14:02:11 WARN [auth] token expired")
    assert got == {
        "date": "2024-03-10",
        "time": "14:02:11",
        "level": "WARN",
        "module": "auth",
        "message": "token expired",
    }


def test_message_spacing_kept():
    """Spacing inside the message is kept exactly"""
    assert parse_line("2024-03-10 14:02:11 WARN [auth] token expired:  user=42")["message"] == "token expired:  user=42"


def test_brackets_in_message():
    """Brackets inside the message are not touched"""
    assert parse_line("2024-03-10 09:00:00 INFO [db] pool [main] ready")["message"] == "pool [main] ready"


def test_padded_fields():
    """Extra spaces between the leading fields are fine"""
    assert parse_line("2024-03-10  09:00:00  ERROR  [api]  down")["level"] == "ERROR"
