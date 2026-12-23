def test_already_shouting():
    """Keep the words whose letters are all uppercase."""
    assert already_shouting(["HEY", "Hey", "NASA2", "ok"]) == ["HEY", "NASA2"]
