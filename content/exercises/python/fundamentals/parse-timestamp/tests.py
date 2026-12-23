def test_iso_passes_through():
    """A plain ISO timestamp comes back unchanged"""
    assert parse_timestamp("2025-01-15T10:30:00") == "2025-01-15T10:30:00"


def test_z_suffix_becomes_offset():
    """A trailing Z is read as +00:00"""
    assert parse_timestamp("2025-01-15T10:30:00Z") == "2025-01-15T10:30:00+00:00"


def test_us_morning():
    """US format with AM"""
    assert parse_timestamp("01/15/2025 09:05 AM") == "2025-01-15T09:05:00"


def test_us_afternoon():
    """US format with PM converts to 24 hour time"""
    assert parse_timestamp("01/15/2025 02:05 PM") == "2025-01-15T14:05:00"


def test_unknown_format_is_none():
    """A format it does not know returns None"""
    assert parse_timestamp("15 Jan 2025") is None


def test_empty_is_none():
    """None and empty string return None"""
    assert parse_timestamp(None) is None
    assert parse_timestamp("") is None
