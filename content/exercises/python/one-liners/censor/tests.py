def test_censor():
    """Swap every occurrence of word for '***'."""
    assert censor("darn it, darn", "darn") == "*** it, ***"
    assert censor("clean", "darn") == "clean"
