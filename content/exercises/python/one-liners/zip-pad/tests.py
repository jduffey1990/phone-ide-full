def test_zip_pad():
    """Match the lists up position by position, carrying on to the end of the LONGER one and usin"""
    assert zip_pad([1, 2, 3], [9], 0) == [(1, 9), (2, 0), (3, 0)]
    assert zip_pad([], ["a"], "-") == [("-", "a")]
    assert zip_pad([1], [2], 0) == [(1, 2)]
    assert zip_pad([], [], 0) == []
