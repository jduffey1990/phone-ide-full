def test_valid_usernames():
    """Keep the names made entirely of letters and/or digits."""
    assert valid_usernames(["bob42", "a_b", "x y", "", "ANN"]) == ["bob42", "ANN"]
