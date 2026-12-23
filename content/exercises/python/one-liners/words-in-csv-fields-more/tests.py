def test_words_in():
    """Break the sentence into words on any run of whitespace."""
    assert words_in("  the  quick\tbrown\nfox ") == ["the", "quick", "brown", "fox"]
    assert words_in("") == []


def test_csv_fields():
    """Break the row apart at every comma: 'a,,b' -> ['a', '', 'b']."""
    assert csv_fields("a,,b") == ["a", "", "b"]
    assert csv_fields("one, two") == ["one", " two"]


def test_key_and_value():
    """Break the line at the FIRST '=' only: 'url=http://x?a=b' -> ['url', 'http://x?a=b']."""
    assert key_and_value("url=http://x?a=b") == ["url", "http://x?a=b"]
    assert key_and_value("k=v") == ["k", "v"]
