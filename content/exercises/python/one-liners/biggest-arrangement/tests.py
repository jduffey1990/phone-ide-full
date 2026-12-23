def test_biggest_arrangement():
    """Order the digit strings so that joined they form the biggest number: ['3', '30', '9'] -> ["""
    assert biggest_arrangement(["3", "30", "34", "5", "9"]) == ["9", "5", "34", "3", "30"]
    assert biggest_arrangement(["10", "2"]) == ["2", "10"]
    assert biggest_arrangement(["7"]) == ["7"]
    assert biggest_arrangement([]) == []
