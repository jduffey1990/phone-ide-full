def test_area_code():
    """The three digits inside the first '(ddd)' in the text, or None if there is no such thing: """
    assert area_code("call (303) 555-1234") == "303"
    assert area_code("(12) or (720) 555-0000") == "720"
    assert area_code("303-555-1234") == None
    assert area_code("") == None
