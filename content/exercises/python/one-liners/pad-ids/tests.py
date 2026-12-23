def test_pad_ids():
    """Left-pad each id with zeros to 5 characters: '42' -> '00042'."""
    assert pad_ids(["42", "7", "12345", "123456"]) == ["00042", "00007", "12345", "123456"]
