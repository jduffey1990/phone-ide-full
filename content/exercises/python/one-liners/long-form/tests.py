from datetime import date, datetime, timedelta, timezone


def test_long_form():
    """Full month name, two-digit day, comma, year: the 5th of March 2024 -> 'March 05, 2024'."""
    assert long_form(date(2024, 3, 10)) == "March 10, 2024"
    assert long_form(date(2024, 3, 5)) == "March 05, 2024"
    assert long_form(date(1999, 12, 31)) == "December 31, 1999"
