def test_headline():
    """Give every word in each title a leading capital: 'the old man' -> 'The Old Man'."""
    assert headline(["the old man", "war AND peace"]) == ["The Old Man", "War And Peace"]
