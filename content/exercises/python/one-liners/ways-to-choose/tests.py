def test_ways_to_choose():
    """How many ways to pick k of n things when order does not matter: (5, 2) -> 10. 0 when k > n"""
    assert ways_to_choose(5, 2) == 10
    assert ways_to_choose(5, 0) == 1
    assert ways_to_choose(52, 5) == 2598960
    assert ways_to_choose(3, 5) == 0
