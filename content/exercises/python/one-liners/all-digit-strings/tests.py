def test_all_digit_strings():
    """Keep the strings made entirely of digits."""
    assert all_digit_strings(["123", "12a", "", "4.5", "007"]) == ["123", "007"]
