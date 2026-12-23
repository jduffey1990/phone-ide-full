def test_number():
    """The prefix comes off"""
    assert ticket_number("TICKET-42") == "42"


def test_letters_after_prefix():
    """Letters that also appear in the prefix are kept"""
    assert ticket_number("TICKET-TEST-7") == "TEST-7"


def test_all_prefix_letters():
    """A tail made of prefix letters survives"""
    assert ticket_number("TICKET-ICE") == "ICE"


def test_no_prefix():
    """No prefix, no change"""
    assert ticket_number("42") == "42"


def test_case_sensitive():
    """Only the exact prefix counts"""
    assert ticket_number("ticket-9") == "ticket-9"
