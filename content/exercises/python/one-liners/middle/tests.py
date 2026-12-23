def test_middle():
    """The middle value once ordered, or the average of the two middle values for an even count. """
    assert middle([3, 1, 2]) == 2
    assert middle([4, 1, 3, 2]) == 2.5
    assert middle([7]) == 7
