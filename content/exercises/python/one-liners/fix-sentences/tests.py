def test_fix_sentences():
    """First letter of each sentence capital, everything after it lowercase."""
    assert fix_sentences(["hello World", "tHIS is it."]) == ["Hello world", "This is it."]
